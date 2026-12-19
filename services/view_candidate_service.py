
from database.db_connection import create_connection


def view_all_candidates():
    connection = create_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM candidates")

        candidates = cursor.fetchall()

        if candidates:
            print("\n--- REGISTERED CANDIDATES ---")

            for candidate in candidates:
                print("\nCandidate ID:", candidate[0])
                print("Candidate Code:", candidate[1])
                print("Full Name:", candidate[2])
                print("Email:", candidate[3])
                print("Phone:", candidate[4])
                print("Qualification:", candidate[5])
                print("Percentage:", candidate[6])
                print("Technology:", candidate[8])
                print("Status:", candidate[10])

        else:
            print("No candidates found.")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()
