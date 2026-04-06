import pandas as pd
import numpy as np

# STEP 1: Load cleaned CSV
df = pd.read_csv("data/trends_clean.csv")

# STEP 2: Basic exploration
print("Loaded data:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

# Average values
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score: {avg_score}")
print(f"Average comments: {avg_comments}")

# STEP 3: NumPy analysis
scores = df["score"].values

print("\n--- NumPy Stats ---")
print("Mean score:", np.mean(scores))
print("Median score:", np.median(scores))
print("Std deviation:", np.std(scores))
print("Max score:", np.max(scores))
print("Min score:", np.min(scores))

# Category with most stories
top_category = df["subreddit"].value_counts().idxmax()
count = df["subreddit"].value_counts().max()

print(f"\nMost stories in: {top_category} ({count} stories)")

# Most commented story
max_comments_row = df.loc[df["num_comments"].idxmax()]

print(f"\nMost commented story: \"{max_comments_row['title']}\" - {max_comments_row['num_comments']} comments")

# STEP 4: Add new columns

# engagement = comments / (score + 1)
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = score > average score
df["is_popular"] = df["score"] > avg_score

# STEP 5: Save result
output_file = "data/trends_analysed.csv"
df.to_csv(output_file, index=False)

print(f"\nSaved to {output_file}")