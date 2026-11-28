import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).parent.parent))

from matching import is_ai_role, skills_in

DATA_FILE = Path(__file__).parent.parent / "data" / "postings.csv"

postings_df = pd.read_csv(DATA_FILE)
ai_postings = postings_df[postings_df["title"].apply(is_ai_role)].copy()

# 1. The skills of each posting (a set per row)
ai_postings["skills"] = ai_postings["description"].fillna("").apply(skills_in)

# 2. One row per skill
all_skills = ai_postings["skills"].explode()

# 3. Count and keep the top 15
skill_counts = all_skills.value_counts().head(15)

# 4. Print in the same format as main.py
print("Top 15 skills in AI postings:")
for i, (skill, count) in enumerate(skill_counts.items(), start=1):
    print(f"{i}. {skill}: {count} ({count / len(ai_postings):.1%})")