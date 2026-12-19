from database.db_connection import create_connection


def record_placement(application_id):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        # Fetch accepted offer and company details
        query = """
            SELECT
                o.application_id,
                o.offered_salary_lpa,
                o.joining_date,
                o.offer_status,
                a.application_status,
                j.company_id
            FROM offers o
            INNER JOIN applications a
                ON o.application_id = a.application_id
            INNER JOIN jobs j
                ON a.job_id = j.job_id
            WHERE o.application_id = %s
        """

        cursor.execute(query, (application_id,))
        offer = cursor.fetchone()

        if offer is None:
            print("Offer or Application Not Found!")
            return

        if offer["offer_status"] != "ACCEPTED":
            print("Placement requires an ACCEPTED offer!")
            return

        if offer["joining_date"] is None:
            print("Joining Date Not Available!")
            return

        if offer["application_status"] == "PLACED":
            print("Application is Already Marked as PLACED!")
            return

        # Check duplicate placement
        cursor.execute(
            "SELECT placement_id FROM placements WHERE application_id = %s",
            (application_id,)
        )

        if cursor.fetchone():
            print("Placement Already Recorded!")
            return

        # Insert placement
        insert_query = """
            INSERT INTO placements
            (application_id, company_id, joining_date, final_salary_lpa)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            application_id,
            offer["company_id"],
            offer["joining_date"],
            offer["offered_salary_lpa"]
        )

        cursor.execute(insert_query, values)

        # Update application status
        cursor.execute(
            "UPDATE applications SET application_status = 'PLACED' WHERE application_id = %s",
            (application_id,)
        )

        connection.commit()

        print("Placement Recorded Successfully!")

    except Exception as error:
        connection.rollback()
        print("Placement Recording Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()