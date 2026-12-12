# Priberry Data Work Sample

## Student Job Board — Application Funnel Analysis

This work sample uses the July–September 2026 application dataset to answer three questions about hiring sources, application completion and employer response times.

### Main findings

- **Referral** has the highest overall hire rate at **10.7 hires per 100 applications**.
- The best source changes by role, so referral is **not** the best channel for every role.
- Applicants who completed all 4 steps were shortlisted **48.4%** of the time, compared with **9.3%** for applicants who completed fewer than 4 steps.
- Paid roles had a **3-day median** time to first reply, compared with **7 days** for unpaid roles.
- **13.1%** of paid applications and **29.6%** of unpaid applications had no reply recorded.

### Cleaning

- Removed **6 duplicate application records**, leaving **1,200 unique applications**.
- Standardized inconsistent `work_mode` labels.
- Kept **15 missing source values as `unknown`** rather than guessing.
- Treated blank `days_to_first_reply` as no reply recorded yet.
- No invalid stipend, reply-time or `steps_done` values were found.

### Files

- `job-board-applications.csv` — original dataset supplied for the work sample.
- `analysis.py` — Python/pandas script that cleans the data, calculates the results and creates the Q3 chart.
- `cleaned_applications.csv` — cleaned output from the script.
- `q3_paid_vs_unpaid_response.png` — chart used in the submission.
- `analysis_workbook.xlsx` — workbook with analysis outputs.
- `manager_note.txt` — short note written for the manager.

### Run it

```bash
pip install pandas matplotlib
python analysis.py
```

The script reads `job-board-applications.csv` from the same folder and recreates the cleaned CSV and chart.

### Method notes

Hire rate is calculated as hires / applications × 100.

For Q2, the comparison is between `steps_done = 4` and `steps_done < 4`. This shows an association; it does not prove that completing all four steps causes shortlisting.

For Q3, median reply time is calculated only for applications with a recorded reply. The no-reply percentage is reported separately.

### Tool-use disclosure

AI assistance was used for parts of the initial code drafting and formatting. The data cleaning choices, calculations and final results were checked against the supplied dataset before submission.
