from database.db_connection import create_connection


def view_all_offers():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT
            offers.offer_id,
            candidates.full_name,
            jobs.job_title,
            companies.company_name,
            offers.offered_salary_lpa,
            offers.offer_date,
            offers.joining_date,
            offers.offer_status
        FROM offers
        INNER JOIN applications
        ON offers.application_id = applications.application_id
        INNER JOIN candidates
        ON applications.candidate_id = candidates.candidate_id
        INNER JOIN jobs
        ON applications.job_id = jobs.job_id
        INNER JOIN companies
        ON jobs.company_id = companies.company_id
        """

        cursor.execute(query)
        results = cursor.fetchall()

        print("\n--- JOB OFFER DETAILS ---")

        if results:
            for offer in results:
                print("\nOffer ID:", offer[0])
                print("Candidate:", offer[1])
                print("Job:", offer[2])
                print("Company:", offer[3])
                print("Salary:", offer[4], "LPA")
                print("Offer Date:", offer[5])
                print("Joining Date:", offer[6])
                print("Status:", offer[7])
        else:
            print("No Job Offers Found!")

    except Exception as error:
        print("Unable to View Offers:", error)

    finally:
        cursor.close()
        connection.close()