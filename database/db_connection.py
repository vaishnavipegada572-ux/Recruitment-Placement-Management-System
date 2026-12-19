
import mysql.connector
from getpass import getpass


def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=getpass("Enter MySQL root password: "),
            database="recruitment_placement_db",
            port=3306
        )

        if connection.is_connected():
            print("Database Connected Successfully!")
            return connection

    except mysql.connector.Error as error:
        print("Database Connection Failed:", error)

    return None
