import pandas as pd


def calculate_match_score(school, profile):
    """
    Calculate a transfer match score from 0-100.

    This is an initial MVP scoring model.
    """

    score = 0

    # -------------------------
    # 1. AFFORDABILITY - 35 pts
    # -------------------------

    budget = profile.get("budget", 0)
    net_price = school.get("net_price")

    if pd.notna(net_price) and budget > 0:
        if net_price <= budget:
            score += 35
        elif net_price <= budget * 1.20:
            score += 20
        else:
            score += 5
    else:
        score += 15

    # -------------------------
    # 2. LOCATION - 20 pts
    # -------------------------

    preferred_state = profile.get("state", "any")
    school_state = school.get("state")

    if preferred_state == "any":
        score += 20
    elif school_state == preferred_state:
        score += 20

    # -------------------------
    # 3. COMPLETION RATE - 20 pts
    # -------------------------

    completion_rate = school.get("completion_rate")

    if pd.notna(completion_rate):
        score += min(float(completion_rate) * 20, 20)

    # -------------------------
    # 4. EARNINGS - 25 pts
    # -------------------------

    earnings = school.get("median_earnings_10yr")

    if pd.notna(earnings):
        if earnings >= 80000:
            score += 25
        elif earnings >= 65000:
            score += 20
        elif earnings >= 50000:
            score += 15
        elif earnings >= 40000:
            score += 10
        else:
            score += 5

    return round(score, 1)


def rank_schools(dataframe, profile):
    """
    Rank schools using a student's transfer preferences.
    """

    ranked = dataframe.copy()

    ranked["match_score"] = ranked.apply(
        lambda school: calculate_match_score(school, profile),
        axis=1
    )

    ranked = ranked.sort_values(
        by="match_score",
        ascending=False
    )

    return ranked