import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_api_key():
    key = os.getenv("COLLEGE_SCORECARD_API_KEY")
    if not key:
        raise RuntimeError("Set COLLEGE_SCORECARD_API_KEY in your environment.")
    return key
BASE_URL = "https://api.data.gov/ed/collegescorecard/v1/schools"


FIELDS = [
    "id",
    "school.name",
    "school.city",
    "school.state",
    "school.ownership",
    "latest.student.size",
    "latest.cost.tuition.in_state",
    "latest.cost.tuition.out_of_state",
    "latest.cost.avg_net_price.overall",
    "latest.admissions.admission_rate.overall",
    "latest.completion.rate_suppressed.overall",
    "latest.earnings.10_yrs_after_entry.median",
    "latest.aid.median_debt.completers.overall"
]


def get_school_by_name(school_name):
    aliases = {"virginia tech": "Virginia Polytechnic Institute and State University", "vt": "Virginia Polytechnic Institute and State University", "uva": "University of Virginia-Main Campus", "university of virginia": "University of Virginia-Main Campus", "gmu": "George Mason University", "jmu": "James Madison University"}
    school_name = aliases.get(school_name.strip().lower(), school_name)
    params = {
        "api_key": get_api_key(),
        "school.name": school_name,
        "fields": ",".join(FIELDS),
        "_per_page": 25
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()
    results = data["results"]

    if not results:
        return []

    requested_name = school_name.strip().lower()

    exact_matches = [
        school
        for school in results
        if school.get("school.name", "").strip().lower()
        == requested_name
    ]

    if exact_matches:
        return exact_matches

    return results


def search_schools(state=None, ownership=None, per_page=100):
    params = {
        "api_key": get_api_key(),
        "_per_page": per_page,
        "_page": 0,
        "school.degrees_awarded.predominant": 3,
        "fields": ",".join(FIELDS)
    }

    if state and state != "any":
        params["school.state"] = state

    if ownership is not None:
        params["school.ownership"] = ownership

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    return data["results"]