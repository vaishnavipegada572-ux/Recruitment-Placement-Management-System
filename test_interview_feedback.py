from services.interview_service import update_interview_feedback

interview_id = int(input("Enter Interview ID: "))
feedback = input("Enter Interview Feedback: ")
status = input("Enter Interview Status (SCHEDULED/COMPLETED/SELECTED/REJECTED): ")

update_interview_feedback(interview_id, feedback, status)