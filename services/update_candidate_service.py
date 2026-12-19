
from database.db_connection import create_connection


def update_candidate_email(candidate_code, new_email):
    connection = create_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        query = "UPDATE candidates SET email = %s WHERE candidate_code = %s"

        cursor.execute(query, (new_email, candidate_code))

        connection.commit()

        if cursor.rowcount > 0:
            print("Candidate Email Updated Successfully!")
        else:
            print("Candidate Not Found!")

    except Exception as error:
        connection.rollback()
        print("Update Failed:", error)

    finally:
        cursor.close()
        connection.close()
