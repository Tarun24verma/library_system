"""Interactive/demo entry point for the library management system."""

from datetime import date, timedelta

from exceptions import LibraryError
from library import Library
from models import Book, FacultyMember, StudentMember


def print_status(lib: Library) -> None:
    print("\n--- Library Inventory ---")
    for book in lib.books.values():
        status = (
            f"Issued to {book.issued_to} (Due: {book.due_date})"
            if book.is_issued
            else "Available"
        )
        print(f"[{book.book_id}] {book.title} by {book.author} -> {status}")


def run_demo() -> None:
    lib = Library("library_data.json")

    lib.add_book(Book("B1", "Clean Code", "Robert C. Martin"))
    lib.add_book(Book("B2", "Introduction to Algorithms", "Cormen et al."))

    lib.add_member(StudentMember("M1", "Alice"))
    lib.add_member(FacultyMember("M2", "Dr. Bob"))

    today = date.today()
    due_student = lib.issue_book("B1", "M1", issue_date=today)
    due_faculty = lib.issue_book("B2", "M2", issue_date=today)
    print(f"Issued B1 to Student Alice. Return deadline: {due_student}")
    print(f"Issued B2 to Faculty Dr. Bob. Return deadline: {due_faculty}")

    print_status(lib)

    # Demonstrate exception handling when issuing an already issued book
    try:
        lib.issue_book("B1", "M2")
    except LibraryError as err:
        print(f"\nHandled error: {err}")

    # Demonstrate returning books (Alice is 3 days late, Dr. Bob is on time)
    late_days, fine = lib.return_book("B1", return_date=due_student + timedelta(days=3))
    print(f"\nReturned B1: {late_days} day(s) late, fine = ${fine:.2f}")

    late_days, fine = lib.return_book("B2", return_date=due_faculty)
    print(f"Returned B2: {late_days} day(s) late, fine = ${fine:.2f}")

    print_status(lib)


if __name__ == "__main__":
    run_demo()
