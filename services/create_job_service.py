from database.db_connection import create_connection


def create_job():

    print("\n--- REGISTER NEW JOB ---")

    company_id = int(input("Enter Company ID: "))
    job_title = input("Enter Job Title: ")
    job_description = input("Enter Job Description: ")
    qualification = input("Enter Required Qualification: ")
    minimum_percentage = float(input("Enter Minimum Percentage: "))
    passing_year = int(input("Enter Passing Year: "))
    technology = input("Enter Required Technology: ")
    skills = input("Enter Required Skills: ")
    maximum_backlogs = int(input("Enter Maximum Backlogs: "))
    salary = float(input("Enter Salary in LPA: "))
    location = input("Enter Job Location: ")
    job_type = input("Enter Job Type: ")

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO jobs
        (company_id, job_title, job_description, required_qualification,
        minimum_percentage, passing_year, required_technology,
        required_skills, maximum_backlogs, salary_lpa, job_location, job_type)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            company_id, job_title, job_description, qualification,
            minimum_percentage, passing_year, technology, skills,
            maximum_backlogs, salary, location, job_type
        )

        cursor.execute(query, values)
        connection.commit()

        print("Job Registered Successfully!")
        print("New Job ID:", cursor.lastrowid)

    except Exception as error:
        connection.rollback()
        print("Job Registration Failed:", error)

    finally:
        cursor.close()
        connection.close()