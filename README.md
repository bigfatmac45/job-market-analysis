# Job Market Analysis: What Drives Pay?

Two data analysis projects on salaries and employment, using pandas, Matplotlib and Seaborn. A lot of the work went into **finding and fixing data quality problems**, and several of those fixes changed the conclusions.

| | Question | Data |
|---|---|---|
| [Part 1](1_us_job_postings_salary.ipynb) | How do salaries differ by experience level and work type? | ~121,000 US LinkedIn job postings (2023–2024) |
| [Part 2](2_sg_graduate_outcomes.ipynb) | How do employment and pay differ across university degrees in Singapore? | Graduate Employment Survey 2012–2022, MOM labour statistics |

## Part 1: US job postings

![Salary by experience level](images/salary_by_experience.png)

**Findings:**
- **Experience drives pay.** The median yearly salary goes from about \$52k at entry level to \$106k at mid-senior level, and \$157k+ for directors.
- **Contract roles look better paid than full-time ones, but mostly aren't.** Contract postings are less often entry-level, and about 90% are hourly rates scaled up to a full year. Within the same experience level, there's no consistent contract premium.

**Cleaning that changed the results:**
- **Only the min and max salaries were converted to yearly figures, not the median.** About 4,400 hourly postings were left at around \$20 "per year", which dragged the averages down.
- **Weekly and biweekly pay periods weren't converted.**
- **Postings without a salary (70%+) had been filled with the overall average,** which hides differences between groups. They're now excluded.
- **Outliers:** the lower IQR bound was negative, so the floor is now the annualised federal minimum wage instead.

## Part 2: Singapore graduates

![Employment vs salary by field](images/employment_vs_salary.png)

**Findings:**
- **Law and Computing & IT** graduates have the highest starting pay. Education, Medicine & Health and Law graduates almost all get full-time permanent jobs.
- Only about **70% of Science and Arts & Social Sciences graduates** start in full-time permanent jobs.
- **COVID-19 hit the 2020 cohort hard:** full-time employment fell from about 85% to 70%, then fully recovered by 2022.

![Graduate trends](images/graduate_trends.png)

**Data quality issues found and fixed:**
- **72% of rows were exact duplicates.**
- **Every 2012 salary was 10× too small** (\$300 instead of \$3,000 a month).
- There was a header row inside the data, `na` stored as text, 35 empty columns and 4 duplicated columns.
- Degree names were grouped into 9 fields with ordered keyword rules, checked by hand. For example, nursing counts as Health rather than Science, and "Social Sciences" isn't counted as Science.

## Running it

```bash
pip install -r requirements.txt
jupyter notebook
```

Part 1 reads `data/linkedin_salaries.csv`, an extract of the five raw files (one is ~470 MB, too big for GitHub). To rebuild it, put the raw files in `data/raw/linkedin/` and run `python prepare_linkedin_data.py`.

## Data sources

- LinkedIn Job Postings 2023–2024 ([Kaggle](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings)), split into five files with filler columns added for the assignment
- [Graduate Employment Survey](https://data.gov.sg/) (data.gov.sg), deliberately corrupted for the assignment
- Ministry of Manpower: [employment by education](https://stats.mom.gov.sg/Pages/EmploymentTimeSeries.aspx) and [Table C1, median gross monthly income](https://stats.mom.gov.sg/Pages/Gross-Monthly-Income-Tables2023.aspx)


**Tools:** Python · pandas · Matplotlib · Seaborn
