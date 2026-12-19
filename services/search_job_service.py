from database.db_connection import create_connection


def search_job():

    job_id = int(input("Enter Job ID: "))

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT job_id, job_title, required_qualification,
        minimum_percentage, passing_year, required_technology,
        required_skills, salary_lpa, job_location, job_status
        FROM jobs
        WHERE job_id = %s
        """

        cursor.execute(query, (job_id,))
        job = cursor.fetchone()

        if job:
            print("\n--- JOB DETAILS ---")
            print("Job ID:", job[0])
            print("Job Title:", job[1])
            print("Qualification:", job[2])
            print("Minimum Percentage:", job[3])
            print("Passing Year:", job[4])
            print("Technology:", job[5])
            print("Skills:", job[6])
            print("Salary:", job[7], "LPA")
            print("Location:", job[8])
            print("Status:", job[9])
        else:
            print("Job Not Found!")

    except Exception as error:
        print("Job Search Failed:", error)

    finally:
        cursor.close()
        connection.close()