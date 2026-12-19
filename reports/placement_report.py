from database.db_connection import create_connection


def generate_placement_report():

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                COUNT(*) AS total_placements,
                COUNT(DISTINCT company_id) AS total_companies,
                AVG(final_salary_lpa) AS average_salary,
                MAX(final_salary_lpa) AS highest_salary,
                MIN(final_salary_lpa) AS lowest_salary
            FROM placements
        """

        cursor.execute(query)
        report = cursor.fetchone()

        print("\n========== PLACEMENT SUMMARY REPORT ==========")
        print("Total Placements:", report["total_placements"])
        print("Total Companies:", report["total_companies"])

        average = report["average_salary"]
        highest = report["highest_salary"]
        lowest = report["lowest_salary"]

        print("Average Salary:", round(float(average), 2) if average is not None else 0, "LPA")
        print("Highest Salary:", float(highest) if highest is not None else 0, "LPA")
        print("Lowest Salary:", float(lowest) if lowest is not None else 0, "LPA")

        print("==============================================")

    except Exception as error:
        print("Report Generation Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()