from database.db_connection import create_connection


def generate_candidate_report():

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                qualification,
                COUNT(*) AS total_candidates
            FROM candidates
            GROUP BY qualification
            ORDER BY qualification
        """

        cursor.execute(query)
        results = cursor.fetchall()

        print("\n========== CANDIDATE QUALIFICATION REPORT ==========")

        if results:
            total = 0

            for item in results:
                count = item["total_candidates"]
                total += count

                print(
                    item["qualification"],
                    ":",
                    count,
                    "Candidates"
                )

            print("-----------------------------------------")
            print("Total Candidates:", total)

        else:
            print("No Candidate Records Found!")

        print("===================================================")

    except Exception as error:
        print("Candidate Report Generation Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()