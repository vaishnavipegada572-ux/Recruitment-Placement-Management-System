
from services.update_candidate_service import update_candidate_email

candidate_code = input("Enter Candidate Code: ")
new_email = input("Enter New Email: ")

update_candidate_email(candidate_code, new_email)
