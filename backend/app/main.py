from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, List, Optional
from pydantic import BaseModel
import shutil
import os
import tempfile

from app.services.pdf_extractor import extract_text_from_pdf
from app.services.skill_extractor import extract_skills
from app.services.scorer import rank_resumes
from app.services.experience_extractor import extract_experience_info
from app.services.metrics import compute_metrics, find_best_threshold

app = FastAPI(title="AI Resume Screener API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "Backend is running"}

@app.post("/api/analyze")
async def analyze_resumes(
    job_description: str = Form(None),
    job_description_file: UploadFile = File(None),
    resumes: List[UploadFile] = File(...)
):
    if not job_description and not job_description_file:
        raise HTTPException(status_code=400, detail="Must provide either job_description text or file")
    
    jd_text = ""
    if job_description:
        jd_text = job_description
    elif job_description_file:
        if job_description_file.filename.endswith('.pdf'):
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_jd:
                shutil.copyfileobj(job_description_file.file, temp_jd)
                temp_jd_path = temp_jd.name
            jd_text = extract_text_from_pdf(temp_jd_path)
            os.remove(temp_jd_path)
        else:
            content = await job_description_file.read()
            jd_text = content.decode('utf-8')
            
    if not jd_text.strip():
        raise HTTPException(status_code=400, detail="Job description text could not be extracted or is empty.")
    
    # Process job description skills and experience
    jd_skills = extract_skills(jd_text)
    jd_experience = extract_experience_info(jd_text)
    
    resume_data = []
    
    for resume in resumes:
        if not resume.filename.endswith('.pdf'):
            continue # skip non-pdf
            
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_res:
            shutil.copyfileobj(resume.file, temp_res)
            temp_res_path = temp_res.name
            
        try:
            resume_text = extract_text_from_pdf(temp_res_path)
            resume_skills = extract_skills(resume_text)
            resume_experience = extract_experience_info(resume_text)
            
            resume_data.append({
                "filename": resume.filename,
                "text": resume_text,
                "skills": resume_skills,
                "experience": resume_experience
            })
        except Exception as e:
            print(f"Error processing {resume.filename}: {e}")
        finally:
            os.remove(temp_res_path)
            
    if not resume_data:
        raise HTTPException(status_code=400, detail="No valid resumes could be processed.")
        
    results = rank_resumes(jd_text, jd_skills, jd_experience, resume_data)
    return {"results": results, "jd_skills": list(jd_skills)}


# ---------------------------------------------------------------------------
# Pydantic models for the /api/metrics endpoint
# ---------------------------------------------------------------------------

class MetricsRequest(BaseModel):
    """
    Body for POST /api/metrics.

    - ranked_results: the list returned by /api/analyze  (results field)
    - ground_truth:   dict mapping filename -> 1 (shortlisted) or 0 (rejected)
    - threshold:      overall_score cutoff to treat a resume as shortlisted
                      (default 50.0 out of 100)
    """
    ranked_results: List[Dict]
    ground_truth: Dict[str, int]
    threshold: Optional[float] = 50.0


@app.post("/api/metrics")
def evaluate_metrics(request: MetricsRequest):
    """
    Evaluate the screener's performance against human-labeled ground truth.

    Returns accuracy, precision, recall, F1, confusion matrix,
    and per-resume breakdown.
    """
    if not request.ranked_results:
        raise HTTPException(status_code=400, detail="ranked_results cannot be empty.")
    if not request.ground_truth:
        raise HTTPException(status_code=400, detail="ground_truth cannot be empty.")
    if not (0 <= request.threshold <= 100):
        raise HTTPException(status_code=400, detail="threshold must be between 0 and 100.")

    result = compute_metrics(
        ranked_results=request.ranked_results,
        ground_truth=request.ground_truth,
        threshold=request.threshold,
    )

    if "error" in result:
        raise HTTPException(status_code=422, detail=result["error"])

    return result


# ---------------------------------------------------------------------------
# Threshold optimisation endpoint
# ---------------------------------------------------------------------------

class OptimizeThresholdRequest(BaseModel):
    """
    Body for POST /api/metrics/optimize-threshold.

    - ranked_results: the list returned by /api/analyze  (results field)
    - ground_truth:   dict mapping filename -> 1 (shortlisted) or 0 (rejected)
    - optimize_for:   metric to maximise — "f1" | "accuracy" | "precision" | "recall"
                      (default "f1")
    - step:           grid spacing for the sweep in score units (default 0.5)
    """
    ranked_results: List[Dict]
    ground_truth: Dict[str, int]
    optimize_for: Optional[str] = "f1"
    step: Optional[float] = 0.5


@app.post("/api/metrics/optimize-threshold")
def optimize_threshold(request: OptimizeThresholdRequest):
    """
    Automatically find the best threshold that maximises the chosen metric.

    The endpoint sweeps every unique score boundary (plus a uniform grid with
    the given step size) and returns:
      - best_threshold: the optimal cutoff
      - best_metrics:   accuracy / precision / recall / F1 at that threshold
      - per_resume:     per-resume breakdown at the best threshold
      - sweep_curve:    full list of (threshold, metrics) for every candidate
                        — handy for plotting a precision-recall or F1 curve
    """
    if not request.ranked_results:
        raise HTTPException(status_code=400, detail="ranked_results cannot be empty.")
    if not request.ground_truth:
        raise HTTPException(status_code=400, detail="ground_truth cannot be empty.")

    valid = {"f1", "accuracy", "precision", "recall"}
    if request.optimize_for not in valid:
        raise HTTPException(
            status_code=400,
            detail=f"optimize_for must be one of {sorted(valid)}.",
        )
    if not (0 < request.step <= 10):
        raise HTTPException(status_code=400, detail="step must be between 0 (exclusive) and 10.")

    result = find_best_threshold(
        ranked_results=request.ranked_results,
        ground_truth=request.ground_truth,
        optimize_for=request.optimize_for,
        step=request.step,
    )

    if "error" in result:
        raise HTTPException(status_code=422, detail=result["error"])

    return result
