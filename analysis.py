import pandas as pd
import matplotlib.pyplot as plt

# Source file supplied for the work sample.
SOURCE_URL = "https://www.insiderone.in/work-samples/data/job-board-applications.csv"
CLEANED_OUTPUT = "cleaned_applications.csv"
CHART_OUTPUT = "q3_paid_vs_unpaid_response.png"

df = pd.read_csv(SOURCE_URL)

# Cleaning
df = df.drop_duplicates(subset="application_id", keep="first").copy()
df["work_mode"] = df["work_mode"].replace({
    "Hybrid": "hybrid", "Remote": "remote", "On-site": "on_site"
})
df["applied_on"] = pd.to_datetime(df["applied_on"])
df["source_clean"] = df["source"].fillna("unknown")
df["paid"] = df["stipend_inr_month"] > 0
df["replied"] = df["days_to_first_reply"].notna()

df.to_csv(CLEANED_OUTPUT, index=False)

# Q1: overall source performance
src = df.groupby("source_clean").agg(
    applications=("application_id", "count"),
    hires=("hired", lambda s: (s == "yes").sum())
)
src["hires_per_100"] = 100 * src["hires"] / src["applications"]
print("\nQ1 — overall source performance")
print(src.sort_values("hires_per_100", ascending=False).round(2))

# Q1: source performance within each role
rows = []
for role in sorted(df["role_category"].unique()):
    for source in sorted(df["source_clean"].unique()):
        x = df[(df["role_category"] == role) & (df["source_clean"] == source)]
        if len(x):
            rows.append({
                "role_category": role,
                "source": source,
                "applications": len(x),
                "hires": (x["hired"] == "yes").sum(),
                "hires_per_100": 100 * (x["hired"] == "yes").mean()
            })
role_results = pd.DataFrame(rows)

print("\nQ1 — by role")
print(role_results.round(2).to_string(index=False))

# Q2: shortlist rate by application completion
all_four = df[df["steps_done"] == 4]
less_than_four = df[df["steps_done"] < 4]
all_four_rate = 100 * (all_four["shortlisted"] == "yes").mean()
less_four_rate = 100 * (less_than_four["shortlisted"] == "yes").mean()

print("\nQ2 — shortlist rate")
print(f"All 4 steps: {all_four_rate:.1f}%")
print(f"Fewer than 4: {less_four_rate:.1f}%")
print(f"Difference: {all_four_rate - less_four_rate:.1f} percentage points")

# Q3: paid vs unpaid
q3 = df.groupby("paid").agg(
    applications=("application_id", "count"),
    replied=("replied", "sum"),
    median_days=("days_to_first_reply", "median")
)
q3["never_reply_pct"] = 100 * (1 - q3["replied"] / q3["applications"])

print("\nQ3 — paid vs unpaid")
print(q3.round(2))

# Q3 chart
labels = ["Paid", "Unpaid"]
median_days = [q3.loc[True, "median_days"], q3.loc[False, "median_days"]]
never_reply = [q3.loc[True, "never_reply_pct"], q3.loc[False, "never_reply_pct"]]

fig, ax1 = plt.subplots(figsize=(8, 5))
ax1.bar(labels, median_days)
ax1.set_ylabel("Median days to first reply")
ax1.set_title("Paid vs unpaid roles: response time and no-reply rate")
for i, value in enumerate(median_days):
    ax1.text(i, value + 0.15, f"{value:.0f} days", ha="center")

ax2 = ax1.twinx()
ax2.plot(labels, never_reply, marker="o")
ax2.set_ylabel("No-reply rate (%)")
for i, value in enumerate(never_reply):
    ax2.text(i, value + 1, f"{value:.1f}%", ha="center")

plt.tight_layout()
plt.savefig(CHART_OUTPUT, dpi=200)
plt.close()
