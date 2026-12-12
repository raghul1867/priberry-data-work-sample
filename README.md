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

- `job-board-applications.csv` — supplied dataset.
- `analysis.py` — Python/pandas analysis.
- `cleaned_applications.csv` — cleaned data produced by the script.
- `results.md` — answers to the three questions.
- `q3_paid_vs_unpaid_response.svg` — chart for Question 3.
- `manager_note.txt` — manager-ready summary.
- `requirements.txt` — Python packages used.

### Run it

From the repository folder:

```bash
pip install -r requirements.txt
python analysis.py
```

The script reads the CSV in the repository, recreates the cleaned CSV, prints the results and recreates the chart.

### Method notes

Hire rate = hires / applications × 100.

Q2 compares shortlist rate for `steps_done = 4` vs `steps_done < 4`. This shows an association; it does not prove that completing all four steps causes shortlisting.

Q3 uses median reply time among applications with a recorded reply and reports the no-reply share separately.

### Tool-use disclosure

AI assistance was used for parts of the initial Python scaffolding and formatting. The cleaning decisions, calculations and final results were reviewed against the supplied dataset, and the manager note was edited before submission.
