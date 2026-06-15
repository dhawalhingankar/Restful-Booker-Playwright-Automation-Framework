"""
Custom Exceptions for API Automation Framework
==============================================
Purpose:
- Create meaningful, specific exceptions instead of using generic ones.
- Make debugging easier by clearly indicating what went wrong.
- Allow better error handling in tests (e.g., assert specific exception types).
"""

class APIBaseError(Exception):
    """Base exception for all API-related errors"""
    pass


class BookingError(APIBaseError):
    """Base exception for all Booking-related errors"""
    pass


class BookingCreationError(BookingError):
    """Raised when creating a booking fails"""
    pass


class BookingNotFoundError(BookingError):
    """Raised when a booking with the given ID is not found"""
    pass


class BookingUpdateError(BookingError):
    """Raised when updating a booking fails"""
    pass


class BookingDeletionError(BookingError):
    """Raised when deleting a booking fails"""
    pass


class AuthenticationError(APIBaseError):
    """Raised when authentication fails"""
    pass


class APIValidationError(APIBaseError):
    """Raised when response validation fails (e.g., Pydantic validation)"""
    pass