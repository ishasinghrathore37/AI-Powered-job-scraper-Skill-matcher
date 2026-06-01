import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://remoteok.com/remote-python-jobs"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

jobs = []

for job in soup.find_all("tr", class_="job"):
    title = job.get("data-position")

    if title:
        jobs.append(title)

df = pd.DataFrame(jobs, columns=["Job Title"])

df.to_csv("jobs.csv", index=False)

print("Jobs scraped successfully!")