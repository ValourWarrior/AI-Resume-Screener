import re

def extract_years_of_experience(text: str) -> float:
    """
    Heuristically extracts the maximum 'years of experience' mentioned in the text.
    Returns 0.0 if no experience is found.
    """
    # Lowercase text for easier matching
    text = text.lower()
    
    # Common patterns for years of experience
    # Matches: "5 years of experience", "5+ yrs experience", "over 10 years experience"
    patterns = [
        r'(\d+(?:\.\d+)?)\s*(?:\+|plus)?\s*(?:years?|yrs?)\s*(?:of\s*)?experience',
        r'experience:?\s*(\d+(?:\.\d+)?)\s*(?:\+|plus)?\s*(?:years?|yrs?)',
        r'(?:with|over|more than)\s*(\d+(?:\.\d+)?)\s*(?:years?|yrs?)(?:\s*of)?\s*experience'
    ]
    
    max_years = 0.0
    
    for pattern in patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            try:
                years = float(match)
                # Cap at 50 years to avoid ridiculous numbers from mis-parses
                if years > max_years and years < 50:
                    max_years = years
            except ValueError:
                continue
                
    return max_years
