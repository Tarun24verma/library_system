"""Custom exceptions for the library management system."""


class LibraryError(Exception):
    """Base exception for library operations."""


class BookNotFoundError(LibraryError):
    """Raised when a book ID does not exist."""


class MemberNotFoundError(LibraryError):
    """Raised when a member ID does not exist."""


class BookNotAvailableError(LibraryError):
    """Raised when trying to issue an already issued book."""


class BookNotIssuedError(LibraryError):
    """Raised when trying to return a book that is not issued."""
