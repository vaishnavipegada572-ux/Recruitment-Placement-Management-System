
from services.interview_service import schedule_interview

application_id = int(input("Enter Application ID: "))
interview_round = input("Enter Interview Round: ")
interview_date = input("Enter Interview Date (YYYY-MM-DD HH:MM:SS): ")
interviewer_name = input("Enter Interviewer Name: ")

schedule_interview(
    application_id,
    interview_round,
    interview_date,
    interviewer_name
)
