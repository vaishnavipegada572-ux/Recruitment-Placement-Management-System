class Candidate:

    def __init__(
        self,
        candidate_code,
        full_name,
        email,
        phone,
        qualification,
        percentage,
        passing_year,
        technology,
        backlogs,
        skills=""
    ):
        self.candidate_code = candidate_code
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.qualification = qualification
        self.percentage = percentage
        self.passing_year = passing_year
        self.technology = technology
        self.backlogs = backlogs
        self.skills = skills
        self.candidate_status = "ACTIVE"

    def display_details(self):
        print("Candidate Code:", self.candidate_code)
        print("Full Name:", self.full_name)
        print("Email:", self.email)
        print("Qualification:", self.qualification)
        print("Percentage:", self.percentage)
        print("Passing Year:", self.passing_year)
        print("Technology:", self.technology)
        print("Skills:", self.skills)
        print("Backlogs:", self.backlogs)
        print("Status:", self.candidate_status)