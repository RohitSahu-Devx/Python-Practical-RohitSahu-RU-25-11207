# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 3 | Question: 3.3
"""Console library management using Book, Member and Library classes."""

from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author):
        if not self.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0


class Library:
    default_loan_days = 14
    fine_per_day = 5.0

    def __init__(self):
        self.catalog = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def search(self, query):
        query = query.lower()
        return [b for b in self.catalog.values()
                if query in b.title.lower() or query in b.author.lower()]

    def issue(self, isbn, member):
        if isbn not in self.catalog:
            raise KeyError("Book not found.")
        book = self.catalog[isbn]
        if not book.available:
            raise ValueError("Book is currently unavailable.")
        if len(member.borrowed) >= 3:
            raise ValueError("Borrowing limit of 3 books reached.")
        due = date.today() + timedelta(days=self.default_loan_days)
        book.available = False
        member.borrowed[isbn] = due
        self.transactions.append(f"ISSUED {isbn} to {member.member_id}; due {due}")
        return due

    def return_book(self, isbn, member, returned_on=None):
        if isbn not in member.borrowed:
            raise ValueError("This member has not borrowed that book.")
        returned_on = returned_on or date.today()
        due = member.borrowed.pop(isbn)
        late_days = max(0, (returned_on - due).days)
        fine = late_days * self.fine_per_day
        member.fine_balance += fine
        self.catalog[isbn].available = True
        self.transactions.append(f"RETURNED {isbn} by {member.member_id}; fine ₹{fine:.2f}")
        return fine

    def show_catalog(self):
        for book in self.catalog.values():
            status = "Available" if book.available else "Issued"
            print(f"{book.isbn} | {book.title} | {book.author} | {status}")


def main():
    library = Library()
    member = Member("M001", "Rohit")
    for data in [
        ("9780135166307", "Python Basics", "John Smith"),
        ("9781492051367", "Data Science Handbook", "Jake VanderPlas"),
        ("9780132350884", "Clean Code", "Robert Martin"),
    ]:
        library.add_book(Book(*data))

    while True:
        print("\n--- LIBRARY MENU ---")
        print("1. Show catalog  2. Search  3. Issue  4. Return  5. Set loan days  6. History  0. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                library.show_catalog()
            elif choice == "2":
                for book in library.search(input("Title/author keyword: ")):
                    print(book.title, "-", book.author, "|", "Available" if book.available else "Issued")
            elif choice == "3":
                isbn = input("ISBN to issue: ").strip()
                print("Due date:", library.issue(isbn, member))
            elif choice == "4":
                isbn = input("ISBN to return: ").strip()
                print(f"Fine: ₹{library.return_book(isbn, member):.2f}")
            elif choice == "5":
                Library.set_loan_days(int(input("New loan period in days: ")))
                print("Loan period updated.")
            elif choice == "6":
                print("\n".join(library.transactions) or "No transactions yet.")
                print("Member fine balance: ₹", member.fine_balance)
            else:
                print("Invalid menu choice.")
        except (ValueError, KeyError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
