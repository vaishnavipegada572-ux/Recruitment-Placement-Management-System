
from database.db_connection import create_connection


def search_candidate(candidate_code):
    connection = create_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        query = "SELECT * FROM candidates WHERE candidate_code = %s"

        cursor.execute(query, (candidate_code,))

        candidate = cursor.fetchone()

        if candidate:
            print("\n--- CANDIDATE DETAILS ---")
            print("Candidate ID:", candidate[0])
            print("Candidate Code:", candidate[1])
            print("Full Name:", candidate[2])
            print("Email:", candidate[3])
            print("Phone:", candidate[4])
            print("Qualification:", candidate[5])
            print("Percentage:", candidate[6])
            print("Technology:", candidate[8])
            print("Status:", candidate[10])

        else:
            print("Candidate Not Found!")

    except Exception as error:
        print("Search Failed:", error)

    finally:
        cursor.close()
        connection.close()
