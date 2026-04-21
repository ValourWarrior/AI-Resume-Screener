import re
from typing import Dict, List, Optional

def _parse_years(text: str) -> List[int]:
    text = text.lower()
    matches = []
    
    # 1. Look for explicit mentions of "X years"
    # Relaxed boundaries to catch more formats
    explicit_patterns = [
        r"(?<!\d)(\d{1,2}(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)",
        r"(?:experience|exp)[\s:]*(\d{1,2}(?:\.\d+)?)"
    ]
    
    for pattern in explicit_patterns:
        for match in re.findall(pattern, text):
            try:
                matches.append(int(float(match)))
            except ValueError:
                pass
                
    # 2. Look for all years mentioned to find the chronological span
    import datetime
    current_year = datetime.datetime.now().year
    
    # Find all 4-digit numbers that look like recent years (1980 to current year)
    years_found = [int(y) for y in re.findall(r"\b(19[8-9]\d|20[0-2]\d)\b", text)]
    
    if years_found:
        min_year = min(years_found)
        
        # If the resume indicates current employment
        if re.search(r"\b(present|current|now|to date)\b", text):
            max_year = current_year
        else:
            max_year = max(years_found)
            
        # If the span makes sense (less than 45 years of experience)
        if max_year > min_year and (max_year - min_year) < 45:
            matches.append(max_year - min_year)
            
    return matches

def classify_experience_level(years: int) -> str:
    if years >= 5:
        return "Senior"
    if years >= 2:
        return "Mid"
    if years > 0:
        return "Entry"
    return "Unknown"

def extract_experience_info(text: str) -> Dict[str, object]:
    """
    Extract total years and basic per-skill experience mentions.
    """
    years = _parse_years(text)
    total_years = max(years) if years else 0

    by_skill: Dict[str, int] = {}
    for match in re.finditer(
        r"\b(\d{1,2})\+?\s*(?:years|yrs)\s+(?:of\s+)?([A-Za-z][A-Za-z0-9\+\#\. ]{1,30})",
        text,
        flags=re.IGNORECASE,
    ):
        count = int(match.group(1))
        # Strip and lower to normalize instead of missing utils_ner
        skill = match.group(2).strip().lower()
        if skill:
            by_skill[skill] = max(by_skill.get(skill, 0), count)

    level = classify_experience_level(total_years)
    return {"total_years": total_years, "level": level, "by_skill": by_skill}

def experience_match_score(jd_exp: Dict[str, object], resume_exp: Dict[str, object]) -> int:
    """Compute 0-100 alignment score between JD and resume levels."""
    jd_level = jd_exp.get("level") if jd_exp else "Unknown"
    resume_level = resume_exp.get("level") if resume_exp else "Unknown"
    
    if jd_level == "Unknown" or resume_level == "Unknown":
        return 50

    levels = {"Entry": 1, "Mid": 2, "Senior": 3}
    jd_value = levels.get(jd_level, 0)
    resume_value = levels.get(resume_level, 0)
    diff = resume_value - jd_value

    if diff >= 0:
        return 95 if diff == 0 else 85
    if diff == -1:
        return 60
    return 35
