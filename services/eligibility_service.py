from database.db_connection import create_connection
from validations.eligibility_engine import check_eligibility


def check_database_eligibility(candidate_code, job_id):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        # Fetch candidate details
        cursor.execute(
            "SELECT * FROM candidates WHERE candidate_code = %s",
            (candidate_code,)
        )

        candidate = cursor.fetchone()

        if candidate is None:
            print("Candidate Not Found!")
            return

        # Fetch job details
        cursor.execute(
            "SELECT * FROM jobs WHERE job_id = %s",
            (job_id,)
        )

        job = cursor.fetchone()

        if job is None:
            print("Job Not Found!")
            return

        # Prepare candidate data
        candidate_data = {
            "qualification": candidate["qualification"] or "",
            "percentage": float(candidate["percentage"] or 0),
            "passing_year": candidate["passing_year"],
            "technology": candidate["technology"] or "",
            "backlogs": candidate["backlogs"] or 0,
            "skills": candidate.get("skills") or ""
        }

        # Prepare job data
        job_data = {
            "qualification": job["required_qualification"] or "",
            "minimum_percentage": float(job["minimum_percentage"] or 0),
            "passing_year": job["passing_year"],
            "technology": job["required_technology"] or "",
            "maximum_backlogs": job["maximum_backlogs"] or 0,
            "skills": job.get("required_skills") or "",
            "job_status": job["job_status"] or ""
        }

        # Check eligibility
        eligible, reasons = check_eligibility(
            candidate_data,
            job_data
        )

        if eligible:
            print("\nCandidate is ELIGIBLE for this job!")
        else:
            print("\nCandidate is NOT ELIGIBLE for this job!")

        for reason in reasons:
            print("-", reason)

    except Exception as error:
        print("Eligibility Check Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()