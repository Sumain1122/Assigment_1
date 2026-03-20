import pandas as pd

# Load data
df = pd.read_csv("data/final/jobs.csv")

print("Total Jobs:", len(df))

# 🔹 Most common companies
print("\nTop Companies:")
print(df["company"].value_counts().head())

# 🔹 Most common locations
print("\nTop Locations:")
print(df["location"].value_counts().head())

# 🔹 Most common job titles
print("\nTop Job Titles:")
print(df["title"].value_counts().head())

# 🔹 Skills (simple keyword extraction)
skills = ["Python", "SQL", "Java", "Excel", "AWS"]

for skill in skills:
    count = df["description"].str.contains(skill, case=False).sum()
    print(f"{skill}: {count}")

# 🔹 Entry-level jobs
entry_jobs = df[df["title"].str.contains("junior|intern", case=False, na=False)]
print("\nEntry Level Jobs:", len(entry_jobs))