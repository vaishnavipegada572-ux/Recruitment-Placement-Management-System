
import os


def save_report(file_name, content):

    os.makedirs("reports", exist_ok=True)

    file_path = os.path.join("reports", file_name)

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        print("Report Saved Successfully!")
        print("File Location:", file_path)

    except OSError as error:
        print("File Saving Failed:", error)


def read_file(file_name):

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            content = file.read()

        return content

    except FileNotFoundError:
        print("File Not Found!")
        return None

    except OSError as error:
        print("File Reading Failed:", error)
        return None
