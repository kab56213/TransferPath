def clean_school_data(school):
    ownership_map = {
        1: "Public",
        2: "Private nonprofit",
        3: "Private for-profit"
    }

    cleaned_school = {
        "id": school.get("id"),
        "name": school.get("school.name"),
        "city": school.get("school.city"),
        "state": school.get("school.state"),
        "ownership": ownership_map.get(
            school.get("school.ownership"),
            "Unknown"
        ),
        "student_size": school.get("latest.student.size"),
        "in_state_tuition": school.get("latest.cost.tuition.in_state"),
        "out_of_state_tuition": school.get("latest.cost.tuition.out_of_state"),
        "net_price": school.get("latest.cost.avg_net_price.overall"),
        "admission_rate": school.get(
            "latest.admissions.admission_rate.overall"
        ),
        "completion_rate": school.get(
            "latest.completion.rate_suppressed.overall"
        ),
        "median_earnings_10yr": school.get(
            "latest.earnings.10_yrs_after_entry.median"
        ),
        "median_debt": school.get(
            "latest.aid.median_debt.completers.overall"     
        )
    }

    return cleaned_school