from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


DATA_FILE = Path(__file__).with_name("library_data.json")


def normalize_text(value: str) -> str:
    return value.strip()


def prompt_non_empty(message: str) -> str:
    while True:
        value = normalize_text(input(message))
        if value:
            return value
        print("Value cannot be empty. Please try again.")


def prompt_int(message: str, minimum: Optional[int] = None) -> int:
    while True:
        raw_value = normalize_text(input(message))
        try:
            value = int(raw_value)
        except ValueError:
            print("Enter a valid whole number.")
            continue

        if minimum is not None and value < minimum:
            print(f"Enter a number greater than or equal to {minimum}.")
            continue
        return value


def prompt_choice(message: str, choices: List[str]) -> str:
    allowed = {choice.lower() for choice in choices}
    while True:
        value = normalize_text(input(message)).lower()
        if value in allowed:
            return value
        print(f"Choose one of: {', '.join(choices)}")


@dataclass
class Book:
    isbn: str
    title: str
    author: str
    year: int
    total_copies: int
    available_copies: int


@dataclass
class Member:
    member_id: str
    name: str
    phone: str
    email: str


@dataclass
class Loan:
    isbn: str
    member_id: str
    issued_on: str


class LibrarySystem:
    def __init__(self) -> None:
        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self.loans: List[Loan] = []
        self.load_data()

    def load_data(self) -> None:
        if not DATA_FILE.exists():
            return

        try:
            with DATA_FILE.open("r", encoding="utf-8") as file_handle:
                data = json.load(file_handle)
        except (OSError, json.JSONDecodeError):
            print("Could not load saved data. Starting with an empty library.")
            return

        self.books = {
            isbn: Book(**book_data)
            for isbn, book_data in data.get("books", {}).items()
        }
        self.members = {
            member_id: Member(**member_data)
            for member_id, member_data in data.get("members", {}).items()
        }
        self.loans = [Loan(**loan_data) for loan_data in data.get("loans", [])]

    def save_data(self) -> None:
        data = {
            "books": {isbn: asdict(book) for isbn, book in self.books.items()},
            "members": {
                member_id: asdict(member)
                for member_id, member in self.members.items()
            },
            "loans": [asdict(loan) for loan in self.loans],
        }
        with DATA_FILE.open("w", encoding="utf-8") as file_handle:
            json.dump(data, file_handle, indent=2)

    def generate_member_id(self) -> str:
        highest = 0
        for member_id in self.members:
            if member_id.startswith("M") and member_id[1:].isdigit():
                highest = max(highest, int(member_id[1:]))
        return f"M{highest + 1:03d}"

    def add_book(self) -> None:
        print("\nAdd Book")
        isbn = prompt_non_empty("ISBN: ")
        if isbn in self.books:
            print("A book with this ISBN already exists.")
            return

        title = prompt_non_empty("Title: ")
        author = prompt_non_empty("Author: ")
        year = prompt_int("Publication year: ", minimum=0)
        total_copies = prompt_int("Number of copies: ", minimum=1)

        self.books[isbn] = Book(
            isbn=isbn,
            title=title,
            author=author,
            year=year,
            total_copies=total_copies,
            available_copies=total_copies,
        )
        print("Book added successfully.")

    def add_member(self) -> None:
        print("\nAdd Member")
        member_id = self.generate_member_id()
        name = prompt_non_empty("Name: ")
        phone = prompt_non_empty("Phone: ")
        email = prompt_non_empty("Email: ")

        self.members[member_id] = Member(
            member_id=member_id,
            name=name,
            phone=phone,
            email=email,
        )
        print(f"Member added successfully. Member ID: {member_id}")

    def list_books(self) -> None:
        print("\nAll Books")
        if not self.books:
            print("No books available.")
            return

        for book in self.books.values():
            print(
                f"ISBN: {book.isbn} | Title: {book.title} | Author: {book.author} | "
                f"Year: {book.year} | Available: {book.available_copies}/{book.total_copies}"
            )

    def list_members(self) -> None:
        print("\nAll Members")
        if not self.members:
            print("No members registered.")
            return

        for member in self.members.values():
            print(
                f"Member ID: {member.member_id} | Name: {member.name} | "
                f"Phone: {member.phone} | Email: {member.email}"
            )

    def search_books(self) -> None:
        print("\nSearch Books")
        query = prompt_non_empty("Search by title, author, or ISBN: ").lower()
        matches = [
            book
            for book in self.books.values()
            if query in book.title.lower()
            or query in book.author.lower()
            or query in book.isbn.lower()
        ]

        if not matches:
            print("No matching books found.")
            return

        for book in matches:
            print(
                f"ISBN: {book.isbn} | Title: {book.title} | Author: {book.author} | "
                f"Year: {book.year} | Available: {book.available_copies}/{book.total_copies}"
            )

    def issue_book(self) -> None:
        print("\nIssue Book")
        isbn = prompt_non_empty("ISBN: ")
        member_id = prompt_non_empty("Member ID: ")

        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if book is None:
            print("Book not found.")
            return
        if member is None:
            print("Member not found.")
            return
        if book.available_copies <= 0:
            print("No copies are currently available.")
            return

        book.available_copies -= 1
        self.loans.append(
            Loan(
                isbn=isbn,
                member_id=member_id,
                issued_on=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            )
        )
        print(f"Book issued to {member.name}.")

    def return_book(self) -> None:
        print("\nReturn Book")
        isbn = prompt_non_empty("ISBN: ")
        member_id = prompt_non_empty("Member ID: ")

        for index, loan in enumerate(self.loans):
            if loan.isbn == isbn and loan.member_id == member_id:
                book = self.books.get(isbn)
                if book is not None:
                    book.available_copies += 1
                del self.loans[index]
                print("Book returned successfully.")
                return

        print("No matching issued book record was found.")

    def list_loans(self) -> None:
        print("\nIssued Books")
        if not self.loans:
            print("No active issues.")
            return

        for loan in self.loans:
            book = self.books.get(loan.isbn)
            member = self.members.get(loan.member_id)
            title = book.title if book else "Unknown Book"
            member_name = member.name if member else "Unknown Member"
            print(
                f"ISBN: {loan.isbn} | Title: {title} | Member ID: {loan.member_id} | "
                f"Member: {member_name} | Issued On: {loan.issued_on}"
            )

    def delete_book(self) -> None:
        print("\nDelete Book")
        isbn = prompt_non_empty("ISBN: ")
        book = self.books.get(isbn)

        if book is None:
            print("Book not found.")
            return

        if any(loan.isbn == isbn for loan in self.loans):
            print("This book cannot be deleted while it is issued to a member.")
            return

        del self.books[isbn]
        print("Book deleted successfully.")

    def delete_member(self) -> None:
        print("\nDelete Member")
        member_id = prompt_non_empty("Member ID: ")
        member = self.members.get(member_id)

        if member is None:
            print("Member not found.")
            return

        if any(loan.member_id == member_id for loan in self.loans):
            print("This member cannot be deleted while books are issued.")
            return

        del self.members[member_id]
        print("Member deleted successfully.")

    def show_summary(self) -> None:
        active_issues = len(self.loans)
        print(
            f"\nSummary | Books: {len(self.books)} | Members: {len(self.members)} | "
            f"Active Issues: {active_issues}"
        )


def print_menu() -> None:
    print(
        "\n===== Library Management System =====\n"
        "1. Add Book\n"
        "2. Add Member\n"
        "3. Show All Books\n"
        "4. Show All Members\n"
        "5. Search Books\n"
        "6. Issue Book\n"
        "7. Return Book\n"
        "8. Show Issued Books\n"
        "9. Delete Book\n"
        "10. Delete Member\n"
        "11. Save Data\n"
        "12. Load Data\n"
        "13. Show Summary\n"
        "0. Exit"
    )


def main() -> None:
    system = LibrarySystem()
    print("Library Management System loaded.")

    while True:
        print_menu()
        choice = prompt_choice("Select an option: ", [str(number) for number in range(14)])

        if choice == "1":
            system.add_book()
        elif choice == "2":
            system.add_member()
        elif choice == "3":
            system.list_books()
        elif choice == "4":
            system.list_members()
        elif choice == "5":
            system.search_books()
        elif choice == "6":
            system.issue_book()
        elif choice == "7":
            system.return_book()
        elif choice == "8":
            system.list_loans()
        elif choice == "9":
            system.delete_book()
        elif choice == "10":
            system.delete_member()
        elif choice == "11":
            system.save_data()
            print("Data saved successfully.")
        elif choice == "12":
            system.load_data()
            print("Data loaded successfully.")
        elif choice == "13":
            system.show_summary()
        elif choice == "0":
            system.save_data()
            print("Data saved. Goodbye.")
            break


if __name__ == "__main__":
    main()