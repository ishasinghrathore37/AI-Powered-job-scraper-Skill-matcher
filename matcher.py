import pandas as pd

resume_skills = [
    "python",
    "machine learning",
    "deep learning",
    "tensorflow",
    "flask"
]

jobs = pd.read_csv("jobs.csv")

results = []

for job in jobs["Job Title"]:

    score = 0

    job_lower = str(job).lower()

    for skill in resume_skills:
        if skill in job_lower:
            score += 1

    match_percentage = (score / len(resume_skills)) * 100

    results.append(match_percentage)

jobs["Match %"] = results

jobs.to_csv("jobs.csv", index=False)

print("Matching completed!")