import pandas as pd
import matplotlib.pyplot as plt

INPUT = "job-board-applications.csv"
CLEANED_OUTPUT = "cleaned_applications.csv"
CHART_OUTPUT = "q3_paid_vs_unpaid_response.svg"

# Load the supplied dataset from this repository.
df = pd.read_csv(INPUT)

# Clean
df = df.drop_duplicates(subset="application_id", keep="first").copy()

df["work_mode"] = df["work_mode"].replace({
    "Hybrid": "hybrid",
    "Remote": "remote",
    "On-site": "on_site"
})

df["applied_on"] = pd.to_datetime(df["applied_on"])
df["source_clean"] = df["source"].fillna("unknown")
df["paid"] = df["stipend_inr_month"] > 0
df["replied"] = df["days_to_first_reply"].notna()

df.to_csv(CLEANED_OUTPUT, index=False)

# Question 1: hire rate by source
source_results = df.groupby("source_clean").agg(
    applications=("application_id", "count"),
    hires=("hired", lambda s: (s == "yes").sum())
)
source_results["hires_per_100"] = (
    100 * source_results["hires"] / source_results["applications"]
)

print("\nQuestion 1 — overall source performance")
print(source_results.sort_values("hires_per_100", ascending=False).round(2))

# Question 1: best source within each role
role_rows = []
for role in sorted(df["role_category"].unique()):
    role_df = df[df["role_category"] == role]

    for source in sorted(role_df["source_clean"].unique()):
        x = role_df[role_df["source_clean"] == source]

        role_rows.append({
            "role_category": role,
            "source": source,
            "applications": len(x),
            "hires": (x["hired"] == "yes").sum(),
            "hires_per_100": 100 * (x["hired"] == "yes").mean()
        })

role_results = pd.DataFrame(role_rows)

print("\nQuestion 1 — by role")
print(role_results.round(2).to_string(index=False))

# Question 2: shortlist rate by number of completed steps
all_four = df[df["steps_done"] == 4]
less_than_four = df[df["steps_done"] < 4]

all_four_rate = 100 * (all_four["shortlisted"] == "yes").mean()
less_four_rate = 100 * (less_than_four["shortlisted"] == "yes").mean()
shortlist_gap = all_four_rate - less_four_rate

print("\nQuestion 2 — shortlist rate")
print(f"All 4 steps: {all_four_rate:.1f}%")
print(f"Fewer than 4: {less_four_rate:.1f}%")
print(f"Difference: {shortlist_gap:.1f} percentage points")

# Question 3: paid vs unpaid reply time
q3 = df.groupby("paid").agg(
    applications=("application_id", "count"),
    replied=("replied", "sum"),
    median_days=("days_to_first_reply", "median")
)
q3["never_reply_pct"] = (
    100 * (1 - q3["replied"] / q3["applications"])
)

print("\nQuestion 3 — paid vs unpaid")
print(q3.round(2))

# Question 3 chart
labels = ["Paid", "Unpaid"]
median_days = [
    q3.loc[True, "median_days"],
    q3.loc[False, "median_days"]
]
never_reply = [
    q3.loc[True, "never_reply_pct"],
    q3.loc[False, "never_reply_pct"]
]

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
plt.savefig(CHART_OUTPUT, format="svg")
plt.close()
