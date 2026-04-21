# Skills Taxonomy Database

This directory contains the comprehensive skill taxonomy database designed for AI-powered resume screening, skill extraction, and candidate matching.

## Files Included

1. **`skills_taxonomy.json`**: The complete hierarchical database structured by category, containing over 300 unique skills and their common aliases.
2. **`skills_taxonomy.csv`**: A flattened, tabular version of the database for easy viewing, bulk editing in Excel/Google Sheets, or importing into SQL databases.
3. **`scripts/generate_taxonomy.py`**: The source Python script used to generate both the JSON and CSV files. Use this script to programmatically extend the taxonomy.

## Database Structure (JSON)

The JSON file follows this hierarchical schema:

```json
{
  "categories": {
    "category_name_key": {
      "skills": ["Primary Skill 1", "Primary Skill 2"],
      "aliases": {
        "Primary Skill 1": ["alias1", "alias2", "abbreviation"],
        "Primary Skill 2": ["alias1", "synonym"]
      }
    }
  }
}
```

### Key Components:
- **`categories`**: The root object containing all 13 major domain categories (e.g., `programming_languages`, `frameworks_libraries`, `data_science_ml`).
- **`skills`**: The canonical, correctly capitalized name of the skill. This is the primary key and the expected output string for the extraction engine.
- **`aliases`**: A dictionary mapping the primary skill to a list of variations, abbreviations, or common misspellings (all lowercase).

## Flat Structure (CSV)

The CSV is flattened for ease of use in Pandas or relational databases:

| Column Name | Description |
| :--- | :--- |
| `skill_name` | The canonical, correctly capitalized primary skill name. |
| `category` | The broad category/domain the skill belongs to. |
| `aliases` | Comma-separated list of synonyms and abbreviations (always includes the lowercase version of the primary skill). |
| `related_skills` | Reserved column for future use to map skill ontologies (e.g., mapping React to JavaScript). |

## How to Use for Skill Extraction

### 1. Regex/Exact String Matching
Iterate through the `aliases` arrays. Since all aliases are normalized to lowercase, convert the target text (resume or JD) to lowercase before performing the match. Use word boundaries (`\b`) to prevent partial matches (e.g., matching "C" inside "React").

### 2. Fuzzy Matching
For catching typos in resumes, use libraries like `FuzzyWuzzy` or `RapidFuzz`. Compare the parsed tokens from the resume against the lists of `aliases`. A Levenshtein distance match of > 90% is generally safe for technical terms.

### 3. NLP Integration (spaCy EntityRuler)
You can directly parse the JSON file to dynamically generate `spaCy` EntityRuler patterns:
```python
import json
from spacy.pipeline import EntityRuler

with open('skills_taxonomy.json') as f:
    taxonomy = json.load(f)

patterns = []
for category, data in taxonomy['categories'].items():
    for skill, aliases in data['aliases'].items():
        for alias in aliases:
            patterns.append({"label": "SKILL", "pattern": alias, "id": skill})

# Add patterns to spaCy ruler...
```

## How to Extend the Taxonomy

To add new skills or categories, it is recommended to update `scripts/generate_taxonomy.py` and run it again, rather than manually editing the JSON or CSV files. This ensures both files stay perfectly in sync.

1. Open `scripts/generate_taxonomy.py`.
2. Locate the relevant category dictionary (or add a new one).
3. Add the canonical skill name to the `"skills"` array.
4. Add the mapping to the `"aliases"` dictionary.
5. Run the script: `python scripts/generate_taxonomy.py`
