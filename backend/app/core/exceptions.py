class AppException(Exception):
    """Base application exception."""


class AIServiceError(AppException):
    """Raised when the AI layer fails."""
