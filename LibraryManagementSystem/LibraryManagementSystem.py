from book import Book
from member import Member


class Library:

    def __init__(self, name=None):
        self.__name = name
        self.__books = []
        self.__members = []

    # =========================
    # MEMBER MANAGEMENT
    # =========================

    def register_member(self, member):
        if not isinstance(member, Member):
            return False

        if member in self.__members:
            return False

        self.__members.append(member)
        return True

    def remove_member(self, member):
        if member in self.__members:
            self.__members.remove(member)
            return True

        return False

    def find_member(self, user_id):
        for member in self.__members:
            if member.user_id == user_id:
                return member

        return None

    def display_members(self):
        if not self.__members:
            print("No members registered.")
            return

        for member in self.__members:
            print(
                f"ID: {member.user_id} | "
                f"Name: {member.name} | "
                f"Contact: {member.contact_info}"
            )

    # =========================
    # BOOK MANAGEMENT
    # =========================

    def add_book(self, book):
        if not isinstance(book, Book):
            return False

        # Prevent duplicate ISBN
        if self.find_book(book.isbn) is not None:
            return False

        self.__books.append(book)
        return True

    def remove_book(self, isbn):
        book = self.find_book(isbn)

        if book is None:
            return False

        # Don't remove a currently borrowed book
        if not book.is_available():
            return False

        self.__books.remove(book)
        return True

    def find_book(self, isbn):
        for book in self.__books:
            if book.isbn == isbn:
                return book

        return None

    def display_books(self):
        if not self.__books:
            print("No books available.")
            return

        print("========== BOOKS ==========")

        for book in self.__books:
            book.display_book_details()

    # =========================
    # BORROW / RETURN
    # =========================

    def lend_book(self, isbn, user_id):

        book = self.find_book(isbn)

        if book is None:
            print("Book not found.")
            return False

        member = self.find_member(user_id)

        if member is None:
            print("Member is not registered.")
            return False

        if book.lend(member):
            print(f"'{book.title}' borrowed successfully.")
            return True

        print("Book cannot be borrowed.")
        return False

    def return_book(self, isbn, user_id):

        book = self.find_book(isbn)

        if book is None:
            print("Book not found.")
            return False

        member = self.find_member(user_id)

        if member is None:
            print("Member is not registered.")
            return False

        if book.return_item(member):
            print(f"'{book.title}' returned successfully.")
            return True

        print("Book cannot be returned.")
        return False