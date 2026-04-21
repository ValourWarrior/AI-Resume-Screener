import spacy
from spacy.pipeline import EntityRuler
import json
import os

# Load the spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def load_taxonomy_patterns():
    """
    Loads the newly generated skills_taxonomy.json and converts its aliases 
    into spaCy EntityRuler patterns.
    """
    # Try multiple locations for the taxonomy file
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))  # backend/
    project_dir = os.path.dirname(base_dir)  # project root (MINI/)
    
    taxonomy_path = None
    for candidate in [
        os.path.join(base_dir, 'skills_taxonomy.json'),      # backend/skills_taxonomy.json
        os.path.join(project_dir, 'skills_taxonomy.json'),    # MINI/skills_taxonomy.json
    ]:
        if os.path.exists(candidate):
            taxonomy_path = candidate
            print(f"[INFO] Taxonomy found at: {candidate}")
            break
    
    patterns = []
    
    if taxonomy_path and os.path.exists(taxonomy_path):
        with open(taxonomy_path, 'r', encoding='utf-8') as f:
            taxonomy = json.load(f)
            
        for category, data in taxonomy.get('categories', {}).items():
            for skill_name, aliases in data.get('aliases', {}).items():
                for alias in aliases:
                    # Using LOWER pattern matching to make it case-insensitive
                    # We tokenize the alias into separate words if it has spaces
                    alias_tokens = [{"LOWER": token.lower()} for token in alias.split()]
                    patterns.append({"label": "SKILL", "pattern": alias_tokens, "id": skill_name})
                    
    return patterns

# Add the EntityRuler to the spaCy pipeline
ruler = nlp.add_pipe("entity_ruler", before="ner")
patterns = load_taxonomy_patterns()

# Add fallback patterns if taxonomy isn't found
if not patterns:
    print("Warning: skills_taxonomy.json not found, using basic fallback.")
    fallback_skills = ["python", "java", "javascript", "react", "machine learning", "sales", "marketing"]
    for skill in fallback_skills:
         patterns.append({"label": "SKILL", "pattern": [{"LOWER": skill}], "id": skill.title()})

ruler.add_patterns(patterns)

def extract_skills(text: str) -> set:
    """
    Extracts skills using spaCy's EntityRuler configured with our custom taxonomy.
    """
    # Create the spaCy doc
    doc = nlp(text)
    
    found_skills = set()
    
    # 1. Extract from Entity Ruler (our taxonomy)
    for ent in doc.ents:
        if ent.label_ == "SKILL":
            # Add the canonical name (the ID we provided in the pattern)
            found_skills.add(ent.ent_id_)
            
    # 2. (Optional) You can still look at ORG or PRODUCT for unknown tools
    for ent in doc.ents:
        if ent.label_ in ["ORG", "PRODUCT"] and ent.text not in found_skills:
            ent_text = ent.text.lower().strip()
            # If it's a short, meaningful word, it might be a new tool not in our DB
            if len(ent_text) > 2 and ent_text not in spacy.lang.en.stop_words.STOP_WORDS:
                # pass # Uncomment to dynamically include unknown tools
                pass
                
    return found_skills
