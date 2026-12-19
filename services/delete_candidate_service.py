
from database.db_connection import create_connection


def delete_candidate(candidate_code):
    connection = create_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        query = "DELETE FROM candidates WHERE candidate_code = %s"

        cursor.execute(query, (candidate_code,))

        connection.commit()

        if cursor.rowcount > 0:
            print("Candidate Deleted Successfully!")
        else:
            print("Candidate Not Found!")

    except Exception as error:
        connection.rollback()
        print("Deletion Failed:", error)

    finally:
        cursor.close()
        connection.close()
