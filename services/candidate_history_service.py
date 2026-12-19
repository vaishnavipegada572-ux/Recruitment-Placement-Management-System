
from database.db_connection import create_connection


def view_candidate_history():

    candidate_code = input("Enter Candidate Code: ")

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT
            candidates.full_name,
            jobs.job_title,
            companies.company_name,
            applications.application_date,
            applications.application_status
        FROM applications
        INNER JOIN candidates
        ON applications.candidate_id = candidates.candidate_id
        INNER JOIN jobs
        ON applications.job_id = jobs.job_id
        INNER JOIN companies
        ON jobs.company_id = companies.company_id
        WHERE candidates.candidate_code = %s
        """

        cursor.execute(query, (candidate_code,))
        results = cursor.fetchall()

        if results:
            print("\n--- CANDIDATE APPLICATION HISTORY ---")

            for item in results:
                print("\nCandidate:", item[0])
                print("Job:", item[1])
                print("Company:", item[2])
                print("Application Date:", item[3])
                print("Application Status:", item[4])
        else:
            print("No Application History Found!")

    except Exception as error:
        print("Unable to View History:", error)

    finally:
        cursor.close()
        connection.close()
