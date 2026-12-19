
class RecruitmentSystemError(Exception):
    """Base exception for the recruitment system."""
    pass


class CandidateNotFoundError(RecruitmentSystemError):
    """Raised when a candidate does not exist."""
    pass


class JobNotFoundError(RecruitmentSystemError):
    """Raised when a job does not exist."""
    pass


class DuplicateApplicationError(RecruitmentSystemError):
    """Raised when a candidate applies for the same job twice."""
    pass


class InvalidDataError(RecruitmentSystemError):
    """Raised when entered data is invalid."""
    pass
