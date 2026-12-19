
from services.application_service import apply_for_job

candidate_code = input("Enter Candidate Code: ")
job_id = int(input("Enter Job ID: "))

apply_for_job(candidate_code, job_id)
