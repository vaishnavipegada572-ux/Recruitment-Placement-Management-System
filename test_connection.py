from database.db_connection import create_connection

connection = create_connection()

if connection:
    print("Python and MySQL are connected successfully!")
    connection.close()
    print("Database connection closed.")
