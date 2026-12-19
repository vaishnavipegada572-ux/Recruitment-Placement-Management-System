
from utilities.custom_exceptions import CandidateNotFoundError
from utilities.logger import log_info, log_error
from utilities.file_handler import save_report, read_file


# Test custom exception
try:
    raise CandidateNotFoundError("Candidate was not found")

except CandidateNotFoundError as error:
    print("Custom Exception Test:", error)


# Test logging
log_info("Recruitment system started successfully")
log_error("Sample error log for testing")

print("Logging Test Completed!")


# Test file handling
save_report(
    "test_report.txt",
    "Recruitment and Placement Management System\nUtility testing successful."
)

content = read_file("reports/test_report.txt")

if content:
    print("\nFile Content:")
    print(content)

print("\nAll Utility Tests Completed!")
