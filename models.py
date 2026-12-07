"""Domain models demonstrating runtime polymorphism."""

from datetime import date, timedelta


class Book:
    """Represents a book in the library."""

    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        issued_to: str | None = None,
        due_date: str | None = None,
    ) -> None:
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued_to = issued_to
        self.due_date = due_date

    @property
    def is_issued(self) -> bool:
        return self.issued_to is not None

    def to_dict(self) -> dict:
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued_to": self.issued_to,
            "due_date": self.due_date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Book":
        return cls(**data)


class Member:
    """Base class for library members."""

    member_type = "member"
    loan_days = 7
    daily_fine = 2.0

    def __init__(self, member_id: str, name: str) -> None:
        self.member_id = member_id
        self.name = name

    def calculate_deadline(self, issue_date: date) -> date:
        """Return the due date for a book issued on issue_date."""
        return issue_date + timedelta(days=self.loan_days)

    def calculate_fine(self, late_days: int) -> float:
        """Return the late fee for overdue days."""
        return max(0, late_days) * self.daily_fine

    def to_dict(self) -> dict:
        return {
            "member_type": self.member_type,
            "member_id": self.member_id,
            "name": self.name,
        }


class StudentMember(Member):
    """Student member with a 14-day loan period and $1/day fine."""

    member_type = "student"
    loan_days = 14
    daily_fine = 1.0


class FacultyMember(Member):
    """Faculty member with a 30-day loan period and $0.50/day fine."""

    member_type = "faculty"
    loan_days = 30
    daily_fine = 0.5


MEMBER_TYPES: dict[str, type[Member]] = {
    "member": Member,
    "student": StudentMember,
    "faculty": FacultyMember,
}


def member_from_dict(data: dict) -> Member:
    """Reconstruct the appropriate Member subclass from a dictionary."""
    cls = MEMBER_TYPES.get(data.get("member_type", "member"), Member)
    return cls(member_id=data["member_id"], name=data["name"])
