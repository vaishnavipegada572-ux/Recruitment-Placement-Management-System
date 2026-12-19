from database.db_connection import create_connection


def update_job():

    job_id = int(input("Enter Job ID: "))
    new_qualification = input("Enter Correct Qualification: ")

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT job_id FROM jobs WHERE job_id = %s",
            (job_id,)
        )

        if cursor.fetchone() is None:
            print("Job ID Not Found!")
            return

        query = "UPDATE jobs SET required_qualification = %s WHERE job_id = %s"

        cursor.execute(query, (new_qualification, job_id))
        connection.commit()

        print("Job Qualification Updated Successfully!")

    except Exception as error:
        connection.rollback()
        print("Job Update Failed:", error)

    finally:
        cursor.close()
        connection.close()