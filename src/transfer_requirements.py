TRANSFER_REQUIREMENTS = {

    "cornell-university": {
        "school_name": "Cornell University",
        "program": "Information Science, Systems, and Technology",
        "status": "verify-current-cycle",

        "note": (
            "Cornell transfer requirements should be verified for the "
            "applicant's admission cycle."
        ),

        "requirements": [
            {
                "id": "calculus-2",
                "name": "Calculus II",
                "required": True
            },
            {
                "id": "calculus-3",
                "name": "Multivariable Calculus",
                "required": True
            },
            {
                "id": "physics",
                "name": "Physics I with Lab",
                "required": True
            },
            {
                "id": "chemistry",
                "name": "General Chemistry with Lab",
                "required": True
            }
        ]
    },


    "university-of-virginia": {
        "school_name": "University of Virginia",
        "program": "Systems Engineering",
        "status": "verify-current-cycle",

        "note": (
            "This readiness view reflects core engineering preparation "
            "and should not be treated as an admission prediction."
        ),

        "requirements": [
            {
                "id": "calculus-1",
                "name": "Calculus I",
                "required": True
            },
            {
                "id": "calculus-2",
                "name": "Calculus II",
                "required": True
            },
            {
                "id": "calculus-3",
                "name": "Calculus III",
                "required": True
            },
            {
                "id": "chemistry",
                "name": "Chemistry I with Lab",
                "required": True
            },
            {
                "id": "programming",
                "name": "Introduction to Programming",
                "required": True
            },
            {
                "id": "physics",
                "name": "Physics I with Lab",
                "required": True
            }
        ]
    },


    "virginia-tech": {
        "school_name": "Virginia Tech",
        "program": "Computational Modeling and Data Analytics",
        "status": "needs-roadmap-verification",

        "note": (
            "Virginia Tech CMDA external-transfer requirements still need "
            "to be verified before course-level readiness is displayed."
        ),

        "requirements": []
    }
}


def normalize_school_name(name):
    name = name.lower().strip()

    aliases = {
        "cornell university": "cornell-university",
        "cornell": "cornell-university",

        "university of virginia": "university-of-virginia",
        "uva": "university-of-virginia",
        "university of virginia-main campus": "university-of-virginia",

        "virginia tech": "virginia-tech",
        "virginia polytechnic institute and state university": "virginia-tech",
        "vt": "virginia-tech"
    }

    return aliases.get(name)


def get_transfer_requirements(school_name):
    school_key = normalize_school_name(school_name)

    if not school_key:
        return None

    return TRANSFER_REQUIREMENTS.get(school_key)


def analyze_readiness(school_name, course_statuses):
    school_data = get_transfer_requirements(school_name)

    if not school_data:
        return {
            "available": False,
            "message": (
                "Transfer requirements are not yet available "
                "for this school."
            )
        }

    requirements = school_data["requirements"]

    if not requirements:
        return {
            "available": False,
            "program": school_data["program"],
            "status": school_data["status"],
            "message": school_data["note"]
        }

    completed = []
    in_progress = []
    planned = []
    missing = []

    for requirement in requirements:
        course_id = requirement["id"]

        status = course_statuses.get(
            course_id,
            "not-taken"
        )

        if status == "completed":
            completed.append(requirement)

        elif status == "in-progress":
            in_progress.append(requirement)

        elif status == "planned":
            planned.append(requirement)

        else:
            missing.append(requirement)

    total_required = len(requirements)

    completed_count = len(completed)
    in_progress_count = len(in_progress)
    planned_count = len(planned)
    missing_count = len(missing)

    accounted_for_count = (
        completed_count
        + in_progress_count
        + planned_count
    )

    if total_required > 0:
        readiness_percent = round(
            (completed_count / total_required) * 100
        )

        accounted_for_percent = round(
            (accounted_for_count / total_required) * 100
        )

    else:
        readiness_percent = 0
        accounted_for_percent = 0

    return {
        "available": True,
        "program": school_data["program"],
        "status": school_data["status"],
        "note": school_data["note"],

        "completed": completed,
        "in_progress": in_progress,
        "planned": planned,
        "missing": missing,

        "completed_count": completed_count,
        "in_progress_count": in_progress_count,
        "planned_count": planned_count,
        "missing_count": missing_count,

        "accounted_for_count": accounted_for_count,
        "total_required": total_required,

        "readiness_percent": readiness_percent,
        "accounted_for_percent": accounted_for_percent
    }