
from validations.eligibility_engine import check_eligibility


candidate = {
    "qualification": "B.Tech CSE",
    "percentage": 55.00,
    "passing_year": 2025,
    "technology": "Java",
    "backlogs": 2
}


job = {
    "qualification": "B.Tech CSE",
    "minimum_percentage": 60.00,
    "passing_year": 2026,
    "technology": "Python",
    "maximum_backlogs": 0
}

eligible, reasons = check_eligibility(candidate, job)

if eligible:
    print("Candidate is ELIGIBLE!")
else:
    print("Candidate is NOT ELIGIBLE!")

for reason in reasons:
    print(reason)
