from sentence_transformers import SentenceTransformer, util

# Load the S-BERT model
# all-MiniLM-L6-v2 is fast and efficient
model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_similarity(text1: str, text2: str) -> float:
    if not text1.strip() or not text2.strip():
        return 0.0
        
    embeddings1 = model.encode(text1, convert_to_tensor=True)
    embeddings2 = model.encode(text2, convert_to_tensor=True)
    
    cosine_scores = util.cos_sim(embeddings1, embeddings2)
    return cosine_scores[0][0].item()

def rank_resumes(jd_text: str, jd_skills: set, jd_experience: float, resume_data: list) -> list:
    results = []
    
    for resume in resume_data:
        text = resume["text"]
        resume_skills = resume["skills"]
        
        # 1. Calculate Semantic Similarity
        semantic_sim = calculate_similarity(jd_text, text)
        
        # 2. Calculate Skill Match
        if len(jd_skills) > 0:
            matching_skills = jd_skills.intersection(resume_skills)
            missing_skills = jd_skills.difference(resume_skills)
            skill_match_percentage = (len(matching_skills) / len(jd_skills)) * 100
        else:
            matching_skills = set()
            missing_skills = set()
            skill_match_percentage = 0.0
            
        # 3. Calculate Experience Match
        resume_experience = resume.get("experience", 0.0)
        
        if jd_experience > 0:
            # If resume has equal or more experience, it's a 100% match.
            # Otherwise, calculate the percentage.
            if resume_experience >= jd_experience:
                experience_match_percentage = 100.0
            else:
                experience_match_percentage = (resume_experience / jd_experience) * 100
        else:
            # If JD does not mention specific experience, we don't penalize.
            # Just give a small bonus for having any experience.
            if resume_experience > 0:
                experience_match_percentage = 100.0
            else:
                experience_match_percentage = 80.0
                
        # 4. Combined Score (50% semantic, 30% skill match, 20% experience match)
        # Normalize semantic_sim from [-1, 1] to [0, 1] then to percentage [0, 100]
        semantic_percentage = max(0, semantic_sim) * 100
        
        overall_score = (0.5 * semantic_percentage) + (0.3 * skill_match_percentage) + (0.2 * experience_match_percentage)
        
        results.append({
            "filename": resume["filename"],
            "overall_score": round(overall_score, 2),
            "semantic_similarity": round(semantic_sim, 4),
            "skill_match_percentage": round(skill_match_percentage, 2),
            "matching_skills": list(matching_skills),
            "missing_skills": list(missing_skills),
            "experience_match_percentage": round(experience_match_percentage, 2),
            "resume_experience": resume_experience,
            "jd_experience": jd_experience,
        })
        
    # Sort by overall score descending
    results.sort(key=lambda x: x["overall_score"], reverse=True)
    
    # Assign ranks
    for i, res in enumerate(results):
        res["rank"] = i + 1
        
    return results
