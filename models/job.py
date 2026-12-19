
class Job:

    def __init__(self, job_title, qualification, minimum_percentage, passing_year, technology, maximum_backlogs, salary_lpa, job_location):
        self.job_title = job_title
        self.qualification = qualification
        self.minimum_percentage = minimum_percentage
        self.passing_year = passing_year
        self.technology = technology
        self.maximum_backlogs = maximum_backlogs
        self.salary_lpa = salary_lpa
        self.job_location = job_location

    def display_job_details(self):
        print("Job Title:", self.job_title)
        print("Qualification:", self.qualification)
        print("Minimum Percentage:", self.minimum_percentage)
        print("Passing Year:", self.passing_year)
        print("Technology:", self.technology)
        print("Maximum Backlogs:", self.maximum_backlogs)
        print("Salary:", self.salary_lpa, "LPA")
        print("Location:", self.job_location)
