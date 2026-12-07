"""File handling helpers for persisting library data in JSON."""

import json
from pathlib import Path

from models import Book, Member, member_from_dict


def load_data(file_path: str | Path) -> tuple[dict[str, Book], dict[str, Member]]:
    """Load books and members from a JSON file, returning empty dicts if missing."""
    path = Path(file_path)
    if not path.exists():
        return {}, {}

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}, {}

    books = {b["book_id"]: Book.from_dict(b) for b in raw.get("books", [])}
    members = {m["member_id"]: member_from_dict(m) for m in raw.get("members", [])}
    return books, members


def save_data(
    file_path: str | Path,
    books: dict[str, Book],
    members: dict[str, Member],
) -> None:
    """Save books and members to a JSON file."""
    payload = {
        "books": [book.to_dict() for book in books.values()],
        "members": [member.to_dict() for member in members.values()],
    }
    Path(file_path).write_text(json.dumps(payload, indent=2), encoding="utf-8")
