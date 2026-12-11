import math
from flask import Flask, request, jsonify, send_from_directory

from src.school_dataset import (
    build_search_dataset,
    build_school_dataset
)

from src.ranking import rank_schools
from src.transfer_requirements import analyze_readiness


def valid_budget(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and value >= 0


app = Flask(__name__, static_folder="dashboard")


@app.route("/")
def home():
    return send_from_directory("dashboard", "index.html")


@app.route("/<path:filename>")
def dashboard_files(filename):
    return send_from_directory("dashboard", filename)


# ---------------------------------------------------
# DECISION MODE
# ---------------------------------------------------

@app.route("/api/recommend", methods=["POST"])
def recommend():
    profile = request.get_json(silent=True)

    if not isinstance(profile, dict) or not profile:
        return jsonify({
            "error": "No profile data received."
        }), 400

    if not valid_budget(profile.get("budget", 0)):
        return jsonify(error="Budget must be a nonnegative number."), 400

    school_type = profile.get("schoolType", "any")

    ownership = None

    if school_type == "public":
        ownership = 1
    elif school_type == "private":
        ownership = 2

    try:
        dataframe = build_search_dataset(
            state=profile.get("state"),
            ownership=ownership
        )

        if dataframe.empty:
            return jsonify({
                "error": "No matching schools were found."
            }), 404

        ranked = rank_schools(
            dataframe,
            profile
        )

        top_matches = ranked.head(10).copy()

        top_matches = top_matches.astype(object).where(
            top_matches.notna(),
            None
        )

        results = top_matches[
            [
                "name",
                "city",
                "state",
                "ownership",
                "student_size",
                "in_state_tuition",
                "out_of_state_tuition",
                "net_price",
                "admission_rate",
                "completion_rate",
                "median_earnings_10yr",
                "median_debt",
                "match_score"
            ]
        ].to_dict(orient="records")

        return jsonify({
            "count": len(results),
            "results": results
        })

    except Exception as error:
        app.logger.warning("Recommendation failed: %s", type(error).__name__)

        return jsonify({
            "error": "TransferPath could not generate recommendations."
        }), 500


# ---------------------------------------------------
# TARGET MODE
# ---------------------------------------------------

@app.route("/api/targets", methods=["POST"])
def compare_targets():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({
            "error": "No target school data received."
        }), 400

    school_names = data.get("schools", [])

    if not isinstance(school_names, list) or not all(isinstance(name, str) for name in school_names):
        return jsonify(error="Schools must be a list of names."), 400
    if len(school_names) > 3:
        return jsonify(error="Enter up to three universities."), 400
    if not valid_budget(data.get("budget", 0)) or not isinstance(data.get("courseStatuses", {}), dict):
        return jsonify(error="Invalid budget or course statuses."), 400

    school_names = [
        name.strip()
        for name in school_names
        if name and name.strip()
    ]

    if not school_names:
        return jsonify({
            "error": "Enter at least one university."
        }), 400

    gpa = data.get("gpa")
    credits = data.get("credits")
    major = data.get("major")
    residency_state = data.get("residencyState")
    budget = data.get("budget", 0)

    course_statuses = data.get(
        "courseStatuses",
        {}
    )

    additional_coursework = data.get(
        "additionalCoursework",
        ""
    )

    try:
        dataframe = build_school_dataset(
            school_names
        )

        if dataframe.empty:
            return jsonify({
                "error": "TransferPath could not find those universities."
            }), 404

        dataframe = dataframe.astype(object).where(
            dataframe.notna(),
            None
        )

        target_results = dataframe[
            [
                "name",
                "city",
                "state",
                "ownership",
                "student_size",
                "in_state_tuition",
                "out_of_state_tuition",
                "net_price",
                "admission_rate",
                "completion_rate",
                "median_earnings_10yr",
                "median_debt"
            ]
        ].to_dict(orient="records")

        for school in target_results:
            readiness = analyze_readiness(
                school["name"],
                course_statuses
            )

            school["readiness"] = readiness

            if (
                residency_state
                and residency_state == school["state"]
            ):
                school["estimated_tuition"] = (
                    school["in_state_tuition"]
                )
            else:
                school["estimated_tuition"] = (
                    school["out_of_state_tuition"]
                )

            net_price = school.get("net_price")

            if net_price is None or not budget:
                affordability = "Not evaluated"

            elif net_price <= budget:
                affordability = "Within budget"

            elif net_price <= budget * 1.20:
                affordability = "Slightly above budget"

            else:
                affordability = "Above budget"

            school["affordability"] = affordability

        return jsonify({
            "count": len(target_results),

            "profile": {
                "gpa": gpa,
                "credits": credits,
                "major": major,
                "residency_state": residency_state,
                "budget": budget,
                "course_statuses": course_statuses,
                "additional_coursework": additional_coursework
            },

            "results": target_results
        })

    except Exception as error:
        app.logger.warning("Target comparison failed: %s", type(error).__name__)

        return jsonify({
            "error": "TransferPath could not compare these schools."
        }), 500


if __name__ == "__main__":
    app.run()