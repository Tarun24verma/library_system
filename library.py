"""Core library operations: issuing books, deadlines, and returns."""

from datetime import date

from exceptions import (
    BookNotAvailableError,
    BookNotFoundError,
    BookNotIssuedError,
    MemberNotFoundError,
)
from models import Book, Member
from storage import load_data, save_data


class Library:
    """Manages books, members, issuing, deadlines, returns, and persistence."""

    def __init__(self, data_file: str = "library_data.json") -> None:
        self.data_file = data_file
        self.books, self.members = load_data(self.data_file)

    def add_book(self, book: Book) -> None:
        self.books[book.book_id] = book
        save_data(self.data_file, self.books, self.members)

    def add_member(self, member: Member) -> None:
        self.members[member.member_id] = member
        save_data(self.data_file, self.books, self.members)

    def _get_book(self, book_id: str) -> Book:
        if book_id not in self.books:
            raise BookNotFoundError(f"Book '{book_id}' not found.")
        return self.books[book_id]

    def _get_member(self, member_id: str) -> Member:
        if member_id not in self.members:
            raise MemberNotFoundError(f"Member '{member_id}' not found.")
        return self.members[member_id]

    def issue_book(
        self, book_id: str, member_id: str, issue_date: date | None = None
    ) -> date:
        """Issue a book to a member and return the calculated due date."""
        book = self._get_book(book_id)
        member = self._get_member(member_id)

        if book.is_issued:
            raise BookNotAvailableError(
                f"Book '{book.title}' is already issued to {book.issued_to}."
            )

        issued_on = issue_date or date.today()
        # Runtime polymorphism: calls the subclass's loan_days / calculate_deadline
        due_date = member.calculate_deadline(issued_on)
        book.issued_to = member.member_id
        book.due_date = due_date.isoformat()
        save_data(self.data_file, self.books, self.members)
        return due_date

    def return_book(
        self, book_id: str, return_date: date | None = None
    ) -> tuple[int, float]:
        """Accept a returned book and return (late_days, fine)."""
        book = self._get_book(book_id)
        if not book.is_issued or book.due_date is None or book.issued_to is None:
            raise BookNotIssuedError(f"Book '{book.title}' is not currently issued.")

        member = self._get_member(book.issued_to)
        returned_on = return_date or date.today()
        due_date = date.fromisoformat(book.due_date)
        late_days = max(0, (returned_on - due_date).days)
        # Runtime polymorphism: fine rate depends on the Member subclass
        fine = member.calculate_fine(late_days)

        book.issued_to = None
        book.due_date = None
        save_data(self.data_file, self.books, self.members)
        return late_days, fine
