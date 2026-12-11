from src.school_dataset import build_school_dataset

schools = [
    "Virginia Tech",
    "University of Virginia",
    "George Mason University"
]

df = build_school_dataset(schools)

comparison = df[
    [
        "name",
        "in_state_tuition",
        "net_price",
        "admission_rate",
        "completion_rate",
        "median_earnings_10yr",
        "median_debt"
    ]
]

print(comparison.to_string(index=False))
print("\nSchools ranked by median earnings:")

ranked = comparison.sort_values(
    by="median_earnings_10yr",
    ascending=False
)

print(
    ranked[
        ["name", "median_earnings_10yr"]
    ].to_string(index=False)
)