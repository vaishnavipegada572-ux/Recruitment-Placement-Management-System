from database.db_connection import create_connection


def schedule_interview(application_id, interview_round, interview_date, interviewer_name):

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
            print("Interview cannot be scheduled for this application!")
            return

        # Schedule interview
        query = """
            INSERT INTO interviews
            (application_id, interview_round, interview_date, interviewer_name, interview_status)
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            application_id,
            interview_round,
            interview_date,
            interviewer_name,
            "SCHEDULED"
        )

        cursor.execute(query, values)
        connection.commit()

        print("Interview Scheduled Successfully!")
        print("Interview ID:", cursor.lastrowid)

    except Exception as error:
        connection.rollback()
        print("Interview Scheduling Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()


def update_interview_feedback(interview_id, feedback, interview_status):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor()

        valid_statuses = ["SCHEDULED", "COMPLETED", "SELECTED", "REJECTED"]

        interview_status = interview_status.strip().upper()

        if interview_status not in valid_statuses:
            print("Invalid Interview Status!")
            print("Allowed Statuses:", ", ".join(valid_statuses))
            return

        # Check interview
        cursor.execute(
            "SELECT interview_id FROM interviews WHERE interview_id = %s",
            (interview_id,)
        )

        interview = cursor.fetchone()

        if interview is None:
            print("Interview Not Found!")
            return

        # Update feedback
        query = """
            UPDATE interviews
            SET feedback = %s, interview_status = %s
            WHERE interview_id = %s
        """

        cursor.execute(
            query,
            (feedback, interview_status, interview_id)
        )

        connection.commit()

        print("Interview Feedback Updated Successfully!")

    except Exception as error:
        connection.rollback()
        print("Feedback Update Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()