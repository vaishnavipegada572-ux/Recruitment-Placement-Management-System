from database.db_connection import create_connection


def view_all_interviews():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT
            interviews.interview_id,
            candidates.full_name,
            jobs.job_title,
            interviews.interview_round,
            interviews.interview_date,
            interviews.interviewer_name,
            interviews.interview_status
        FROM interviews
        INNER JOIN applications
        ON interviews.application_id = applications.application_id
        INNER JOIN candidates
        ON applications.candidate_id = candidates.candidate_id
        INNER JOIN jobs
        ON applications.job_id = jobs.job_id
        """

        cursor.execute(query)
        results = cursor.fetchall()

        print("\n--- INTERVIEW DETAILS ---")

        if results:
            for interview in results:
                print("\nInterview ID:", interview[0])
                print("Candidate:", interview[1])
                print("Job:", interview[2])
                print("Round:", interview[3])
                print("Date:", interview[4])
                print("Interviewer:", interview[5])
                print("Status:", interview[6])
        else:
            print("No Interviews Found!")

    except Exception as error:
        print("Unable to View Interviews:", error)

    finally:
        cursor.close()
        connection.close()