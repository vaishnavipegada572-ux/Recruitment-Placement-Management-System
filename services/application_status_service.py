
from database.db_connection import create_connection


def update_application_status():

    application_id = int(input("Enter Application ID: "))

    print("\n--- APPLICATION STATUS ---")
    print("1. APPLIED")
    print("2. SHORTLISTED")
    print("3. SELECTED")
    print("4. REJECTED")
    print("5. PLACED")

    choice = input("Enter Your Choice: ")

    status_options = {
        "1": "APPLIED",
        "2": "SHORTLISTED",
        "3": "SELECTED",
        "4": "REJECTED",
        "5": "PLACED"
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
            "SELECT application_id FROM applications WHERE application_id = %s",
            (application_id,)
        )

        if cursor.fetchone() is None:
            print("Application Not Found!")
            return

        cursor.execute(
            "UPDATE applications SET application_status = %s WHERE application_id = %s",
            (new_status, application_id)
        )

        connection.commit()

        print("Application Status Updated Successfully!")
        print("New Status:", new_status)

    except Exception as error:
        connection.rollback()
        print("Application Status Update Failed:", error)

    finally:
        cursor.close()
        connection.close()
