
''' USER'''
# from user import User
# class TestUser(User):

#     def display_dashboard(self):
#         print("User Dashboard")

#     def can_borrow_books(self):
#         return True


# def main():

#     # Create user
#     u1 = TestUser("Alice", 98380479)

#     # Test name
#     print("Name:", u1.name)

#     # Test contact
#     print("Contact:", u1.contact_info)

#     # Test ID
#     print("User ID:", u1.user_id)

#     # Test setter
#     u1.name = "Bob"
#     print("Updated Name:", u1.name)

#     # Test total users
#     print("Total Users:", User.get_total_users())

#     # Test methods
#     u1.display_dashboard()
#     print("Can borrow:", u1.can_borrow_books())


# if __name__ == "__main__":
#     main()
''' MEMBER '''
# from member import *


# def main():
#     m1 = Member("Alice", 98380479)

#     print("Name:", m1.name)
#     print("Contact:", m1.contact_info)
#     print("User ID:", m1.user_id)

#     print("\nCan borrow:", m1.can_borrow_books())

#     m1.increment_borrow_count()
#     print("Can borrow after 1 book:", m1.can_borrow_books())

#     m1.display_dashboard()


# if __name__ == "__main__":
#     main()

''' Lending --> book , member'''
# from member import Member
# from book import Book


# def main():

#     member = Member("Alice", 98380479)

#     book = Book(
#         "978-1234567890",
#         "Python Basics",
#         "John Smith"
#     )

#     print("========== BOOK TEST ==========")

#     book.display_book_details()

#     print("\nCan member borrow?")
#     print(member.can_borrow_books())

#     print("\n========== LEND BOOK ==========")
#     print("Book available:", book.is_available())
#     result = book.lend(member)

#     print("Lend successful:", result)
#     print("Book available:", book.is_available())

#     print("\n========== TRY LEND AGAIN ==========")

#     result = book.lend(member)

#     print("Lend successful:", result)
#     print("Book available:", book.is_available())

#     print("\n========== RETURN BOOK ==========")

#     result = book.return_item(member)

#     print("Return successful:", result)
#     print("Book available:", book.is_available())

#     print("\n========== MEMBER DASHBOARD ==========")

#     member.display_dashboard()


# if __name__ == "__main__":
#     main()

'''Textbook --> member,textbook'''
# from member import Member
# from textbook import TextBook


# def main():

#     member = Member("Alice", 98380479)

#     book = TextBook(
#         "978-123456789",
#         "Python Programming",
#         "John Smith",
#         "Computer Science",
#         3
#     )

#     print("========== BOOK DETAILS ==========")
#     book.display_book_details()

#     print("\n========== AVAILABILITY ==========")
#     print("Available:", book.is_available())

#     print("\n========== BORROW ==========")
#     result = book.lend(member)

#     print("Borrow successful:", result)
#     print("Available:", book.is_available())

#     print("\n========== MEMBER ==========")
#     member.display_dashboard()

#     print("\n========== RETURN ==========")
#     result = book.return_item(member)

#     print("Return successful:", result)
#     print("Available:", book.is_available())

#     print("\n========== MEMBER ==========")
#     member.display_dashboard()


# if __name__ == "__main__":
#     main()
''' Novel --> Book,Member'''
# from novel import NovelBook


# def main():

#     novel = NovelBook(
#         "978-123456789",
#         "The Alchemist",
#         "Paulo Coelho",
#         "Adventure"
#     )

#     novel.display_book_details()

#     print("Available:", novel.is_available())


# if __name__ == "__main__":
#     main()
'''member management in LMS'''
# from LibraryManagementSystem import Library
# from member import Member


# def main():

#     library = Library("Central Library")

#     member1 = Member("Alice", 98380479)
#     member2 = Member("Bob", 98765432)

#     # Register members
#     print("Register Alice:", library.register_member(member1))
#     print("Register Bob:", library.register_member(member2))

#     # Try registering Alice again
#     print("Register Alice again:", library.register_member(member1))

#     # Display members
#     print()
#     library.display_members()

#     # Find member
#     print("\n========== FIND MEMBER ==========")

#     member = library.find_member(member1.user_id)

#     if member:
#         print("Member found:", member.name)
#     else:
#         print("Member not found.")


# if __name__ == "__main__":
#     main()
''' Book management in LMS '''

from LibraryManagementSystem import Library
from member import Member
from textbook import TextBook
from novel import NovelBook


def main():

    library = Library("Central Library")

    # =========================
    # CREATE MEMBERS
    # =========================

    alice = Member("Alice", 98380479)
    bob = Member("Bob", 98765432)

    # =========================
    # REGISTER MEMBERS
    # =========================

    print("Register Alice:",
          library.register_member(alice))

    print("Register Bob:",
          library.register_member(bob))

    # =========================
    # CREATE BOOKS
    # =========================

    book1 = TextBook(
        "T-001",
        "Python Programming",
        "John Smith",
        "Computer Science",
        3
    )

    book2 = NovelBook(
        "N-001",
        "The Alchemist",
        "Paulo Coelho",
        "Adventure"
    )

    # =========================
    # ADD BOOKS
    # =========================

    print("\nAdd TextBook:",
          library.add_book(book1))

    print("Add Novel:",
          library.add_book(book2))

    # Try duplicate
    duplicate = TextBook(
        "T-001",
        "Another Python Book",
        "Someone",
        "Programming",
        1
    )

    print("Add duplicate:",
          library.add_book(duplicate))

    # =========================
    # DISPLAY BOOKS
    # =========================

    print("\n========== ALL BOOKS ==========")
    library.display_books()

    # =========================
    # SEARCH BOOK
    # =========================

    print("\n========== SEARCH BOOK ==========")

    book = library.find_book("T-001")

    if book:
        print("Found:", book.title)
    else:
        print("Book not found.")

    # =========================
    # BORROW BOOK
    # =========================

    print("\n========== BORROW ==========")

    library.lend_book(
        "T-001",
        alice.user_id
    )

    # =========================
    # CHECK BOOK
    # =========================

    print("\nAvailable:",
          book1.is_available())

    print("\nAlice's dashboard:")
    alice.display_dashboard()

    # =========================
    # TRY BORROW AGAIN
    # =========================

    print("\n========== BORROW AGAIN ==========")

    library.lend_book(
        "T-001",
        bob.user_id
    )

    # =========================
    # RETURN BOOK
    # =========================

    print("\n========== RETURN ==========")

    library.return_book(
        "T-001",
        alice.user_id
    )

    print("\nAvailable:",
          book1.is_available())

    alice.display_dashboard()

    # =========================
    # REMOVE BOOK
    # =========================

    print("\n========== REMOVE BOOK ==========")

    print(
        "Remove:",
        library.remove_book("N-001")
    )


if __name__ == "__main__":
    main()