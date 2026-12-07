# Library Management System

A simple, modular Python library management system demonstrating OOP, runtime polymorphism, custom exception handling, and JSON file persistence.

## Features
- **Book Issuing & Deadlines**: Calculates return deadlines based on member type (`StudentMember`: 14 days, `FacultyMember`: 30 days).
- **Book Returns & Fines**: Calculates overdue days and late fees using runtime polymorphism (`$1.00/day` for students, `$0.50/day` for faculty).
- **Exception Handling**: Custom exceptions for missing books/members, unavailable books, and invalid returns.
- **File Persistence**: Automatically saves and loads books and members in `library_data.json`.

## Project Structure
- `exceptions.py` — Custom `LibraryError` exception classes
- `models.py` — `Book` and `Member` (`StudentMember`, `FacultyMember`) classes
- `storage.py` — JSON file load/save helpers
- `library.py` — Core `Library` class (`add_book`, `add_member`, `issue_book`, `return_book`)
- `main.py` — Demo script

## Run
```bash
python main.py
```
