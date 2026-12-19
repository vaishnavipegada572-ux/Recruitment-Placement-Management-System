
from database.db_connection import create_connection


def search_company():

    company_id = int(input("Enter Company ID: "))

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT company_id, company_name, email, location, industry, company_status
        FROM companies
        WHERE company_id = %s
        """

        cursor.execute(query, (company_id,))
        company = cursor.fetchone()

        if company:
            print("\n--- COMPANY DETAILS ---")
            print("Company ID:", company[0])
            print("Company Name:", company[1])
            print("Email:", company[2])
            print("Location:", company[3])
            print("Industry:", company[4])
            print("Status:", company[5])
        else:
            print("Company Not Found!")

    except Exception as error:
        print("Company Search Failed:", error)

    finally:
        cursor.close()
        connection.close()

