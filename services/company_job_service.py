
from database.db_connection import create_connection


def view_jobs_by_company():

    company_id = int(input("Enter Company ID: "))

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT jobs.job_id, jobs.job_title,
        jobs.required_qualification, jobs.salary_lpa,
        jobs.job_location, jobs.job_status
        FROM jobs
        INNER JOIN companies
        ON jobs.company_id = companies.company_id
        WHERE companies.company_id = %s
        """

        cursor.execute(query, (company_id,))
        results = cursor.fetchall()

        if results:
            print("\n--- COMPANY JOB DETAILS ---")

            for job in results:
                print("\nJob ID:", job[0])
                print("Job Title:", job[1])
                print("Qualification:", job[2])
                print("Salary:", job[3], "LPA")
                print("Location:", job[4])
                print("Status:", job[5])
        else:
            print("No Jobs Found for This Company!")

    except Exception as error:
        print("Unable to View Company Jobs:", error)

    finally:
        cursor.close()
        connection.close()
