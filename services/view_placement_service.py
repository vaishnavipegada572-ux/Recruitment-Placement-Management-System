
from database.db_connection import create_connection


def view_all_placements():

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT
            placements.placement_id,
            candidates.candidate_code,
            candidates.full_name,
            companies.company_name,
            placements.joining_date,
            placements.final_salary_lpa,
            placements.placement_status
        FROM placements
        INNER JOIN applications
        ON placements.application_id = applications.application_id
        INNER JOIN candidates
        ON applications.candidate_id = candidates.candidate_id
        INNER JOIN companies
        ON placements.company_id = companies.company_id
        """

        cursor.execute(query)

        placements = cursor.fetchall()

        if placements:
            print("\n--- PLACEMENT RECORDS ---")

            for placement in placements:
                print("\nPlacement ID:", placement[0])
                print("Candidate Code:", placement[1])
                print("Candidate Name:", placement[2])
                print("Company Name:", placement[3])
                print("Joining Date:", placement[4])
                print("Final Salary:", placement[5], "LPA")
                print("Placement Status:", placement[6])

        else:
            print("No Placement Records Found!")

    except Exception as error:
        print("Error:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()
