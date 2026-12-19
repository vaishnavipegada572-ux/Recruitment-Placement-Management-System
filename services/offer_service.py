from database.db_connection import create_connection


def create_job_offer(application_id, offered_salary, offer_date, joining_date):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        # Check application
        cursor.execute(
            "SELECT application_id, application_status FROM applications WHERE application_id = %s",
            (application_id,)
        )

        application = cursor.fetchone()

        if application is None:
            print("Application Not Found!")
            return

        if application["application_status"] in ("REJECTED", "PLACED"):
            print("Offer cannot be created for this application!")
            return

        # Check whether candidate has a selected interview
        cursor.execute(
            "SELECT interview_id FROM interviews WHERE application_id = %s AND interview_status = 'SELECTED'",
            (application_id,)
        )

        selected_interview = cursor.fetchone()

        if selected_interview is None:
            print("Offer cannot be created! Candidate has not been selected in an interview.")
            return

        # Prevent duplicate offers
        cursor.execute(
            "SELECT offer_id FROM offers WHERE application_id = %s",
            (application_id,)
        )

        existing_offer = cursor.fetchone()

        if existing_offer is not None:
            print("An offer already exists for this application!")
            return

        if float(offered_salary) <= 0:
            print("Offered salary must be greater than zero!")
            return

        # Create offer
        cursor.execute(
            "INSERT INTO offers (application_id, offered_salary_lpa, offer_date, joining_date) VALUES (%s, %s, %s, %s)",
            (application_id, offered_salary, offer_date, joining_date)
        )

        # Update application status
        cursor.execute(
            "UPDATE applications SET application_status = 'SELECTED' WHERE application_id = %s",
            (application_id,)
        )

        connection.commit()

        print("Job Offer Created Successfully!")

    except Exception as error:
        connection.rollback()
        print("Offer Creation Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()


def update_offer_status(offer_id, offer_status):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor()

        valid_statuses = ["PENDING", "ACCEPTED", "REJECTED", "WITHDRAWN"]

        offer_status = offer_status.strip().upper()

        if offer_status not in valid_statuses:
            print("Invalid Offer Status!")
            print("Allowed Statuses:", ", ".join(valid_statuses))
            return

        cursor.execute(
            "SELECT offer_id FROM offers WHERE offer_id = %s",
            (offer_id,)
        )

        offer = cursor.fetchone()

        if offer is None:
            print("Offer Not Found!")
            return

        cursor.execute(
            "UPDATE offers SET offer_status = %s WHERE offer_id = %s",
            (offer_status, offer_id)
        )

        connection.commit()

        print("Offer Status Updated Successfully!")

    except Exception as error:
        connection.rollback()
        print("Offer Status Update Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()