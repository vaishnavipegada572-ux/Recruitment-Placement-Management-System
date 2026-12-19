from database.db_connection import create_connection


def view_all_companies():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        SELECT company_id, company_name, email, location, industry, company_status
        FROM companies
        """

        cursor.execute(query)
        results = cursor.fetchall()

        print("\n--- COMPANY DETAILS ---")

        if results:
            for company in results:
                print("\nCompany ID:", company[0])
                print("Company Name:", company[1])
                print("Email:", company[2])
                print("Location:", company[3])
                print("Industry:", company[4])
                print("Status:", company[5])
        else:
            print("No Companies Found!")

    except Exception as error:
        print("Unable to View Companies:", error)

    finally:
        cursor.close()
        connection.close()
        
def register_company():

    print("\n--- REGISTER NEW COMPANY ---")

    company_name = input("Enter Company Name: ")
    email = input("Enter Company Email: ")
    location = input("Enter Company Location: ")
    industry = input("Enter Industry: ")

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO companies
        (company_name, email, location, industry)
        VALUES (%s, %s, %s, %s)
        """

        values = (company_name, email, location, industry)

        cursor.execute(query, values)
        connection.commit()

        print("Company Registered Successfully!")

    except Exception as error:
        connection.rollback()
        print("Company Registration Failed:", error)

    finally:
        cursor.close()
        connection.close()