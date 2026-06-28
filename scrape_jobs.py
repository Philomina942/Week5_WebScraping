import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "https://realpython.github.io/fake-jobs/"
response = requests.get(url)
print(response.status_code)


soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())

job_titles = soup.find_all("h2", class_="title is-5")
print(job_titles)
print(len(job_titles))
print(job_titles[0].text)
for title in job_titles:
    print(title.text.strip())


companies = soup.find_all("h3", class_="subtitle is-6 company")
print("Number of job titles:", len(job_titles))
print("Number of companies:", len(companies))

print(job_titles[0].text.strip())
print(companies[0].text.strip())

titles = []
company_names = []
for title, company in zip(job_titles, companies):
    titles.append(title.text.strip())
    company_names.append(company.text.strip())

print(titles[:5])
print(company_names[:5])


df = pd.DataFrame({
    "Job Title": titles,
    "Company": company_names
})

print(df.head())


df.to_csv("fake_jobs.csv", index=False)
print("CSV file created successfully!")