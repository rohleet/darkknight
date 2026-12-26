class DarkKnightException(Exception):
    """Base exception for Dark Knight application."""

    pass


class AnalysisException(DarkKnightException):
    """Raised when an analysis operation fails."""

    pass


class InvalidInputException(DarkKnightException):
    """Raised when an input is invalid."""

    pass


class DetectorException(DarkKnightException):
    """Raised when a detector encounters an error."""

    pass