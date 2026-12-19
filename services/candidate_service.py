from database.db_connection import create_connection


def register_candidate(candidate):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO candidates
            (
                candidate_code,
                full_name,
                email,
                phone,
                qualification,
                percentage,
                passing_year,
                technology,
                backlogs,
                skills,
                candidate_status
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            candidate.candidate_code,
            candidate.full_name,
            candidate.email,
            candidate.phone,
            candidate.qualification,
            candidate.percentage,
            candidate.passing_year,
            candidate.technology,
            candidate.backlogs,
            getattr(candidate, "skills", ""),
            candidate.candidate_status
        )

        cursor.execute(query, values)
        connection.commit()

        print("Candidate Registered Successfully!")

    except Exception as error:
        connection.rollback()
        print("Candidate Registration Failed:", error)

    finally:
        if cursor:
            cursor.close()

        connection.close()