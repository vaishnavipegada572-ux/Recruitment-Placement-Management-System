def check_eligibility(candidate, job):

    reasons = []

    # Qualification check
    candidate_qualification = candidate["qualification"].strip().lower()
    required_qualification = job["qualification"].strip().lower()

    if required_qualification not in candidate_qualification:
        reasons.append("Qualification does not match")

    # Percentage check
    if candidate["percentage"] < job["minimum_percentage"]:
        reasons.append("Percentage is below the required limit")

    # Passing year check
    if candidate["passing_year"] != job["passing_year"]:
        reasons.append("Passing year does not match")

    # Technology check
    candidate_technologies = [
        item.strip().lower()
        for item in candidate["technology"].replace("+", ",").split(",")
        if item.strip()
    ]

    required_technologies = [
        item.strip().lower()
        for item in job["technology"].replace("+", ",").split(",")
        if item.strip()
    ]

    missing_technologies = [
        item for item in required_technologies
        if item not in candidate_technologies
    ]

    if missing_technologies:
        reasons.append(
            "Missing technology: " + ", ".join(missing_technologies)
        )

    # Skills check
    candidate_skills = [
        skill.strip().lower()
        for skill in (candidate.get("skills") or "").split(",")
        if skill.strip()
    ]

    required_skills = [
        skill.strip().lower()
        for skill in (job.get("skills") or "").split(",")
        if skill.strip()
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in candidate_skills
    ]

    if missing_skills:
        reasons.append("Missing skills: " + ", ".join(missing_skills))

    # Backlog check
    if candidate["backlogs"] > job["maximum_backlogs"]:
        reasons.append("Candidate has too many backlogs")

    # Job status check
    if job.get("job_status", "").upper() != "OPEN":
        reasons.append("Job is not open")

    if reasons:
        return False, reasons

    return True, ["Candidate is eligible for this job"]