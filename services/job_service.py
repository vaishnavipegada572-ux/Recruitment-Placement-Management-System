
from database.db_connection import create_connection


def view_all_jobs():
    connection = create_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        query = "SELECT * FROM jobs WHERE job_status = 'OPEN'"

        cursor.execute(query)

        jobs = cursor.fetchall()

        if jobs:
            print("\n--- AVAILABLE JOB OPENINGS ---")

            for job in jobs:
                print("\nJob ID:", job[0])
                print("Company ID:", job[1])
                print("Job Title:", job[2])
                print("Qualification:", job[4])
                print("Minimum Percentage:", job[5])
                print("Passing Year:", job[6])
                print("Technology:", job[7])
                print("Salary:", job[10], "LPA")
                print("Location:", job[11])
                print("Job Status:", job[13])

        else:
            print("No Open Jobs Available.")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()
