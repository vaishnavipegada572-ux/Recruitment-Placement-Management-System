
from services.offer_service import create_job_offer

application_id = int(input("Enter Application ID: "))
offered_salary = float(input("Enter Offered Salary (LPA): "))
offer_date = input("Enter Offer Date (YYYY-MM-DD): ")
joining_date = input("Enter Joining Date (YYYY-MM-DD): ")

create_job_offer(
    application_id,
    offered_salary,
    offer_date,
    joining_date
)
