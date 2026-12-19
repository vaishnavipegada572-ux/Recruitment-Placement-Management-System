
from database.db_connection import create_connection


def filter_candidates():

    print("\n--- CANDIDATE FILTER ---")
    print("1. Filter by Qualification")
    print("2. Filter by Technology")
    print("3. Filter by Passing Year")

    choice = input("Enter Your Choice: ")

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor()

        if choice == "1":
            value = input("Enter Qualification: ")
            query = "SELECT candidate_code, full_name, qualification, technology FROM candidates WHERE qualification = %s"
            cursor.execute(query, (value,))

        elif choice == "2":
            value = input("Enter Technology: ")
            query = "SELECT candidate_code, full_name, qualification, technology FROM candidates WHERE technology LIKE %s"
            cursor.execute(query, ("%" + value + "%",))

        elif choice == "3":
            value = int(input("Enter Passing Year: "))
            query = "SELECT candidate_code, full_name, qualification, technology FROM candidates WHERE passing_year = %s"
            cursor.execute(query, (value,))

        else:
            print("Invalid Choice!")
            return

        results = cursor.fetchall()

        if results:
            print("\n--- FILTERED CANDIDATES ---")

            for candidate in results:
                print("\nCandidate Code:", candidate[0])
                print("Name:", candidate[1])
                print("Qualification:", candidate[2])
                print("Technology:", candidate[3])

        else:
            print("No Matching Candidates Found!")

    except Exception as error:
        print("Filtering Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()
