from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import csv

# Start browser
driver = webdriver.Chrome()

# Open website
driver.get("https://realpython.github.io/fake-jobs/")

time.sleep(3)

# Find job cards
jobs = driver.find_elements(By.CLASS_NAME, "card-content")

links = []

for job in jobs:
    try:
        link = job.find_element(By.TAG_NAME, "a").get_attribute("href")
        links.append(link)
    except:
        continue

driver.quit()

# Save links to CSV
with open("data/raw/job_links.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["job_url"])

    for link in links:
        writer.writerow([link])

print("✅ Job links saved successfully!")