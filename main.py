
from services.application_status_service import update_application_status
from services.company_job_service import view_jobs_by_company
from reports.candidate_report import generate_candidate_report
from reports.placement_report import generate_placement_report
from services.search_company_service import search_company
from services.search_candidate_email_service import search_candidate_by_email
from services.candidate_history_service import view_candidate_history
from services.candidate_status_service import update_candidate_status
from services.search_job_service import search_job
from services.update_job_service import update_job
from services.create_job_service import create_job
from services.company_service import view_all_companies, register_company
from services.view_offer_service import view_all_offers
from services.view_interview_service import view_all_interviews
from services.filter_candidate_service import filter_candidates
from services.candidate_service import register_candidate
from services.view_candidate_service import view_all_candidates
from services.search_candidate_service import search_candidate
from services.job_service import view_all_jobs
from services.application_service import apply_for_job
from services.view_application_service import view_all_applications
from services.interview_service import schedule_interview, update_interview_feedback
from services.offer_service import create_job_offer, update_offer_status
from services.placement_service import record_placement
from services.view_placement_service import view_all_placements
from models.candidate import Candidate


def main():

    while True:

        print("\n===== RECRUITMENT AND PLACEMENT MANAGEMENT SYSTEM =====")
        print("1. Register Candidate")
        print("2. View All Candidates")
        print("3. Search Candidate")
        print("4. View Available Jobs")
        print("5. Apply for Job")
        print("6. View All Applications")
        print("7. Schedule Interview")
        print("8. Update Interview Feedback")
        print("9. Create Job Offer")
        print("10. Update Offer Status")
        print("11. Record Placement")
        print("12. View Placements")
        print("13. Generate Placement Report")
        print("14. Filter Candidates")
        print("15. View All Interviews")
        print("16. View All Job Offers")
        print("17. View All Companies")
        print("18. Register New Company")
        print("19. Register New Job")
        print("20. Update Job Qualification")
        print("21. Search Job by ID")
        print("22. Update Candidate Status")
        print("23. View Candidate Application History")
        print("24. Search Company")
        print("25. Search Candidate by Email")
        print("26. View Jobs by Company")
        print("27. Candidate Qualification Report")
        print("28. Update Application Status")
        print("0. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        try:

            if choice == "1":

                candidate = Candidate(
                    input("Candidate Code: ").strip(),
                    input("Full Name: ").strip(),
                    input("Email: ").strip(),
                    input("Phone: ").strip(),
                    input("Qualification: ").strip(),
                    float(input("Percentage: ")),
                    int(input("Passing Year: ")),
                    input("Technology: ").strip(),
                    int(input("Backlogs: ")),
                    input("Skills (comma separated): ").strip()
                )

                register_candidate(candidate)

            elif choice == "2":
                view_all_candidates()

            elif choice == "3":
                code = input("Enter Candidate Code: ").strip()
                search_candidate(code)

            elif choice == "4":
                view_all_jobs()

            elif choice == "5":
                code = input("Enter Candidate Code: ").strip()
                job_id = int(input("Enter Job ID: "))
                apply_for_job(code, job_id)

            elif choice == "6":
                view_all_applications()

            elif choice == "7":
                application_id = int(input("Application ID: "))
                interview_round = input("Interview Round: ").strip()
                interview_date = input("Interview Date (YYYY-MM-DD HH:MM:SS): ").strip()
                interviewer = input("Interviewer Name: ").strip()

                schedule_interview(
                    application_id,
                    interview_round,
                    interview_date,
                    interviewer
                )

            elif choice == "8":
                interview_id = int(input("Interview ID: "))
                feedback = input("Feedback: ").strip()
                status = input(
                    "Status (SCHEDULED/COMPLETED/SELECTED/REJECTED): "
                ).strip()

                update_interview_feedback(
                    interview_id,
                    feedback,
                    status
                )

            elif choice == "9":
                application_id = int(input("Application ID: "))
                salary = float(input("Offered Salary (LPA): "))
                offer_date = input("Offer Date (YYYY-MM-DD): ").strip()
                joining_date = input("Joining Date (YYYY-MM-DD): ").strip()

                create_job_offer(
                    application_id,
                    salary,
                    offer_date,
                    joining_date
                )

            elif choice == "10":
                offer_id = int(input("Offer ID: "))
                status = input(
                    "Offer Status (PENDING/ACCEPTED/REJECTED/WITHDRAWN): "
                ).strip()

                update_offer_status(offer_id, status)

            elif choice == "11":
                application_id = int(input("Application ID: "))
                record_placement(application_id)

            elif choice == "12":
                view_all_placements()

            elif choice == "13":
                generate_placement_report()

            elif choice == "14":
                filter_candidates()

            elif choice == "15":
                view_all_interviews()

            elif choice == "16":
                view_all_offers()

            elif choice == "17":
                view_all_companies()

            elif choice == "18":
                register_company()

            elif choice == "19":
                create_job()

            elif choice == "20":
                update_job()

            elif choice == "21":
                search_job()

            elif choice == "22":
                update_candidate_status()

            elif choice == "23":
                view_candidate_history()

            elif choice == "24":
                search_company()

            elif choice == "25":
                search_candidate_by_email()

            elif choice == "26":
                view_jobs_by_company()

            elif choice == "27":
                generate_candidate_report()

            elif choice == "28":
                update_application_status()

            elif choice == "0":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid Choice! Please Try Again.")

        except ValueError:
            print("Invalid Input! Please enter the correct value.")

        except Exception as error:
            print("An Unexpected Error Occurred:", error)


if __name__ == "__main__":
    main()
