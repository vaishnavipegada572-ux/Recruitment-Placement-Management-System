
from database.db_connection import create_connection


def view_all_applications():

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT
            applications.application_id,
            candidates.candidate_code,
            candidates.full_name,
            jobs.job_title,
            applications.application_date,
            applications.application_status
        FROM applications
        INNER JOIN candidates
        ON applications.candidate_id = candidates.candidate_id
        INNER JOIN jobs
        ON applications.job_id = jobs.job_id
        """

        cursor.execute(query)

        applications = cursor.fetchall()

        if applications:
            print("\n--- ALL JOB APPLICATIONS ---")

            for application in applications:
                print("\nApplication ID:", application[0])
                print("Candidate Code:", application[1])
                print("Candidate Name:", application[2])
                print("Job Title:", application[3])
                print("Application Date:", application[4])
                print("Application Status:", application[5])

        else:
            print("No Applications Found!")

    except Exception as error:
        print("Error:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()
