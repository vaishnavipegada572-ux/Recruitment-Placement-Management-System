
from services.delete_candidate_service import delete_candidate

candidate_code = input("Enter Candidate Code to Delete: ")

confirmation = input("Are you sure you want to delete? (yes/no): ")

if confirmation.lower() == "yes":
    delete_candidate(candidate_code)
else:
    print("Deletion Cancelled.")
