
from database.db_connection import create_connection


def update_candidate_status():

    candidate_code = input("Enter Candidate Code: ")

    print("\n--- UPDATE CANDIDATE STATUS ---")
    print("1. ACTIVE")
    print("2. SHORTLISTED")
    print("3. SELECTED")
    print("4. PLACED")
    print("5. REJECTED")

    choice = input("Enter Your Choice: ")

    status_options = {
        "1": "ACTIVE",
        "2": "SHORTLISTED",
        "3": "SELECTED",
        "4": "PLACED",
        "5": "REJECTED"
    }

    if choice not in status_options:
        print("Invalid Status Choice!")
        return

    new_status = status_options[choice]

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT candidate_id FROM candidates WHERE candidate_code = %s",
            (candidate_code,)
        )

        if cursor.fetchone() is None:
            print("Candidate Not Found!")
            return

        cursor.execute(
            "UPDATE candidates SET candidate_status = %s WHERE candidate_code = %s",
            (new_status, candidate_code)
        )

        connection.commit()

        print("Candidate Status Updated Successfully!")
        print("New Status:", new_status)

    except Exception as error:
        connection.rollback()
        print("Status Update Failed:", error)

    finally:
        cursor.close()
        connection.close()
