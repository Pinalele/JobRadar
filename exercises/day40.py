import csv
import time
from collections import Counter
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).parent.parent / "data" / "postings.csv"


# Part A1: read with csv
start = time.perf_counter()
with open(DATA_FILE, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
csv_read_time = time.perf_counter() - start
print(f"csv read: {csv_read_time:.3f} seconds ({len(rows)} rows)")

# Part A2: read with pandas
start = time.perf_counter()
postings_df = pd.read_csv(DATA_FILE)
pandas_read_time = time.perf_counter() - start
print(f"pandas read: {pandas_read_time:.3f} seconds ({len(postings_df)} rows)")

# Part B1: count pay periods with Counter
start = time.perf_counter()
period_counter = Counter([row["pay_period"] for row in rows])
counter_time = time.perf_counter() - start
print(f"Counter: {counter_time:.4f} seconds")
print(period_counter.most_common())

# Part B2: count pay periods with pandas
start = time.perf_counter()
period_counts = postings_df["pay_period"].value_counts(dropna=False)
value_counts_time = time.perf_counter() - start
print(f"value_counts: {value_counts_time:.4f} seconds")
print(period_counts)
