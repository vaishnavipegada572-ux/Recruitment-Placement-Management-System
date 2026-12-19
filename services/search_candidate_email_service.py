
from database.db_connection import create_connection


def search_candidate_by_email():

    email = input("Enter Candidate Email: ")

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT candidate_code, full_name, email, phone,
        qualification, percentage, passing_year,
        technology, backlogs, candidate_status
        FROM candidates
        WHERE email = %s
        """

        cursor.execute(query, (email,))
        candidate = cursor.fetchone()

        if candidate:
            print("\n--- CANDIDATE DETAILS ---")
            print("Candidate Code:", candidate[0])
            print("Name:", candidate[1])
            print("Email:", candidate[2])
            print("Phone:", candidate[3])
            print("Qualification:", candidate[4])
            print("Percentage:", candidate[5])
            print("Passing Year:", candidate[6])
            print("Technology:", candidate[7])
            print("Backlogs:", candidate[8])
            print("Status:", candidate[9])
        else:
            print("Candidate Not Found!")

    except Exception as error:
        print("Candidate Search Failed:", error)

    finally:
        cursor.close()
        connection.close()
