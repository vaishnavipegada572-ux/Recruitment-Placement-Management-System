from models.candidate import Candidate
from services.candidate_service import register_candidate

candidate = Candidate(
    candidate_code="CAN003",
    full_name="Rahul Patil",
    email="rahul.patil@example.com",
    phone="9876543211",
    qualification="B.Tech CSE",
    percentage=75.00,
    passing_year=2026,
    technology="Python",
    backlogs=0,
    skills="Python, MySQL, Flask"
)

register_candidate(candidate)