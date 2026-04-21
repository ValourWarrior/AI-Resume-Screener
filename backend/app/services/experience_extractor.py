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
                matches.append(float(match))
            except ValueError:
                pass
                
    # 2. Look for date ranges (e.g., 2018 - 2021) to find the chronological span
    import datetime
    current_year = datetime.datetime.now().year
    year_ranges = []
    
    # Match patterns like: 2018 - 2021, 2020 to Present
    range_pattern = r"\b(19[8-9]\d|20[0-2]\d)\s*(?:-|to|–|until)\s*(present|current|now|to\s*date|19[8-9]\d|20[0-2]\d)\b"
    
    for match in re.finditer(range_pattern, text):
        start_year = int(match.group(1))
        end_str = match.group(2).replace(" ", "")
        
        if end_str in ('present', 'current', 'now', 'todate'):
            end_year = current_year
        else:
            try:
                end_year = int(end_str)
            except ValueError:
                continue
                
        # If the span makes sense (less than 45 years of experience)
        if end_year >= start_year and (end_year - start_year) < 45:
            year_ranges.append((start_year, end_year))
            
    if year_ranges:
        # Merge overlapping ranges
        year_ranges.sort()
        merged = [year_ranges[0]]
        for current in year_ranges[1:]:
            previous = merged[-1]
            if current[0] <= previous[1]:
                merged[-1] = (previous[0], max(previous[1], current[1]))
            else:
                merged.append(current)
                
        total_span = sum(end - start for start, end in merged)
        if total_span > 0:
            matches.append(float(total_span))
            
    return [int(round(m)) for m in matches]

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
    
    # Improved regex for per-skill experience mentions
    skill_pattern = r"(?<!\d)(\d{1,2}(?:\.\d+)?)\+?\s*(?:years?|yrs?)(?:\s+of)?(?:\s+experience)?(?:\s+in\s+|\s+with\s+|\s+)(?!experience\b)([A-Za-z][A-Za-z0-9\+\#\. ]{1,30})"
    
    for match in re.finditer(
        skill_pattern,
        text,
        flags=re.IGNORECASE,
    ):
        try:
            count = int(round(float(match.group(1))))
        except ValueError:
            continue
            
        skill_raw = match.group(2).strip().lower()
        # Clean up skill (stop at punctuation)
        skill = re.split(r'[.,\n;]', skill_raw)[0].strip()
        
        if skill and len(skill) > 1 and skill not in ("a", "the", "an", "my", "this", "that"):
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
