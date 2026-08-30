from abc import ABC,abstractmethod
from lendable import Lendable


class Book(Lendable):

    def __init__(self, isbn=None, title=None, author=None):
        self.__isbn = isbn
        self.__title = title
        self.__author = author
        self.__is_available = True

    def lend(self, user):
        if self.__is_available and user.can_borrow_books():
            self.__is_available = False
            user.increment_borrow_count()
            return True

        return False

    def return_item(self, user):
        if not self.__is_available:
            self.__is_available = True
            user.decrement_borrow_count()
            return True

        return False

    def is_available(self):
        return self.__is_available

    @property
    def isbn(self):
        return self.__isbn

    @property
    def title(self):
        return self.__title

    @property
    def author(self):
        return self.__author
    
    # def display_book_details(self):
    #     print("--- Book Details ---")
    #     print(f"ISBN   : {self.__isbn}")
    #     print(f"Title  : {self.__title}")
    #     print(f"Author : {self.__author}")
    #     print(f"Available : {self.__is_available}")
    
    @abstractmethod
    def display_book_details(self):
        pass
    
