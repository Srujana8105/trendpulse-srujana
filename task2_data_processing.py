import pandas as pd
import json
import glob

# STEP 1: Load latest JSON file automatically
file = glob.glob("data/trends_*.json")[0]

with open(file) as f:
    data = json.load(f)

df = pd.DataFrame(data)

print(f"Loaded {len(df)} stories from {file}")

# STEP 2: Remove duplicates (based on post_id)
df = df.drop_duplicates(subset="post_id")
print("After removing duplicates:", len(df))

# STEP 3: Remove missing important values
df = df.dropna(subset=["post_id", "title", "score"])
print("After removing nulls:", len(df))

# STEP 4: Fix data types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# STEP 5: Remove low-quality posts
df = df[df["score"] >= 5]
print("After removing low scores:", len(df))

# STEP 6: Clean text (remove extra spaces)
df["title"] = df["title"].str.strip()

# STEP 7: Save cleaned CSV
output_file = "data/trends_clean.csv"
df.to_csv(output_file, index=False)

print(f"\nSaved {len(df)} rows to {output_file}")

# STEP 8: Summary
print("\nStories per category:")
print(df["subreddit"].value_counts())