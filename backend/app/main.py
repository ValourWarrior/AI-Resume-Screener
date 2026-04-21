from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import shutil
import os
import tempfile

from app.services.pdf_extractor import extract_text_from_pdf
from app.services.skill_extractor import extract_skills
from app.services.scorer import rank_resumes
from app.services.experience_extractor import extract_years_of_experience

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
    jd_experience = extract_years_of_experience(jd_text)
    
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
            resume_experience = extract_years_of_experience(resume_text)
            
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
