from src.school_dataset import build_search_dataset
from src.ranking import rank_schools


profile = {
    "gpa": 3.8,
    "credits": 40,
    "major": "data-science",
    "state": "VA",
    "budget": 30000,
    "schoolType": "public"
}


df = build_search_dataset(
    state=profile["state"],
    ownership=1
)


ranked = rank_schools(
    df,
    profile
)


print(
    ranked[
        [
            "name",
            "city",
            "state",
            "net_price",
            "completion_rate",
            "median_earnings_10yr",
            "match_score"
        ]
    ]
    .head(10)
    .to_string(index=False)
)