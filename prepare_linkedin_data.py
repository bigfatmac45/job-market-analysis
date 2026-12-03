"""
Builds data/linkedin_salaries.csv from the five raw LinkedIn job-posting files.

The raw files are too large for GitHub (one is ~470 MB), so the repo includes
only the small extract this script produces. To rebuild it, place the raw files
in data/raw/linkedin/ and run:

    python prepare_linkedin_data.py

Each raw file holds a different slice of the same postings, keyed by job_id,
plus filler columns ("Easter Egg", "Unimportant Column") that are dropped here
by reading only the columns needed.
"""
from pathlib import Path

import pandas as pd

RAW = Path("data/raw/linkedin")
OUT = Path("data/linkedin_salaries.csv")


def main():
    titles = pd.read_csv(RAW / "postings1.csv", usecols=["job_id", "company_name", "title"], low_memory=False)
    max_salary = pd.read_csv(RAW / "postings2.csv", usecols=["job_id", "max_salary"])  # skip the huge description column
    pay = pd.read_csv(RAW / "postings3.csv", usecols=["job_id", "pay_period", "med_salary", "min_salary"])
    job_type = pd.read_csv(RAW / "postings4.csv", usecols=["job_id", "formatted_work_type", "formatted_experience_level"])
    titles_check = pd.read_excel(RAW / "postings5.xlsx", usecols=["job_id", "company_name", "title"])

    df = (
        titles
        .merge(max_salary, on="job_id")
        .merge(pay, on="job_id")
        .merge(job_type, on="job_id")
        # postings5 repeats job_id/company/title; an inner join keeps only postings that agree on all three
        .merge(titles_check, on=["job_id", "company_name", "title"])
    )

    df = df[["job_id", "title", "pay_period", "min_salary", "med_salary", "max_salary",
             "formatted_work_type", "formatted_experience_level"]]
    df.to_csv(OUT, index=False)
    print(f"Wrote {len(df):,} postings to {OUT}")


if __name__ == "__main__":
    main()
