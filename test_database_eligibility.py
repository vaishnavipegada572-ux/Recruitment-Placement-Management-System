from services.eligibility_service import check_database_eligibility

print("\n===== CANDIDATE ELIGIBILITY CHECK =====")

candidate_code = input("Enter Candidate Code: ").strip()
job_id = int(input("Enter Job ID: "))

check_database_eligibility(candidate_code, job_id)