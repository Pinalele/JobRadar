import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).parent.parent))

from matching import is_ai_role

DATA_FILE = Path(__file__).parent.parent / "data" / "postings.csv"

postings_df = pd.read_csv(DATA_FILE)
ai_postings = postings_df[postings_df["title"].apply(is_ai_role)].copy()

description_lengths = ai_postings["description"].str.len()

avg_chars = description_lengths.mean()

avg_tokens = avg_chars / 4

total_tokens = avg_tokens * len(ai_postings)

price_per_million = 0.10

estimated_cost = total_tokens / 1_000_000 * price_per_million

print(f"Average description: {avg_chars:,.0f} characters")
print(f"Average tokens per description: {avg_tokens:,.0f}")
print(f"Total tokens ({len(ai_postings)} postings): {total_tokens:,.0f}")
print(f"Estimated cost: ${estimated_cost:.4f}")