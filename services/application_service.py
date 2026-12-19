from database.db_connection import create_connection
from validations.eligibility_engine import check_eligibility


def apply_for_job(candidate_code, job_id):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        # Fetch active candidate
        cursor.execute(
            "SELECT * FROM candidates WHERE candidate_code = %s AND candidate_status = 'ACTIVE'",
            (candidate_code,)
        )

        candidate = cursor.fetchone()

        if candidate is None:
            print("Active Candidate Not Found!")
            return

        # Fetch job
        cursor.execute(
            "SELECT * FROM jobs WHERE job_id = %s",
            (job_id,)
        )

        job = cursor.fetchone()

        if job is None:
            print("Job Not Found!")
            return

        # Prepare candidate details
        candidate_data = {
            "qualification": candidate["qualification"] or "",
            "percentage": float(candidate["percentage"] or 0),
            "passing_year": candidate["passing_year"],
            "technology": candidate["technology"] or "",
            "backlogs": candidate["backlogs"] or 0,
            "skills": candidate.get("skills") or ""
        }

        # Prepare job details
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

        if not eligible:
            print("Application Rejected! Candidate is not eligible.")

            for reason in reasons:
                print("-", reason)

            return

        # Submit application
        cursor.execute(
            "INSERT INTO applications (candidate_id, job_id) VALUES (%s, %s)",
            (candidate["candidate_id"], job["job_id"])
        )

        connection.commit()

        print("Job Application Submitted Successfully!")

    except Exception as error:
        connection.rollback()

        if "1062" in str(error):
            print("You have already applied for this job!")
        else:
            print("Application Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()