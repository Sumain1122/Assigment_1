from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import csv

driver = webdriver.Chrome()

driver.get("https://realpython.github.io/fake-jobs/")

time.sleep(3)

# Scroll to load all jobs
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)

jobs = driver.find_elements(By.CLASS_NAME, "card-content")

links = []

for job in jobs:
    try:
        link = job.find_element(By.TAG_NAME, "a").get_attribute("href")
        links.append(link)
    except:
        continue

driver.quit()

# Save CSV
with open("data/raw/job_links.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["job_url"])

    for link in links:
        writer.writerow([link])

print(f"✅ Total links saved: {len(links)}")