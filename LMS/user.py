from abc import ABC, abstractmethod


class User(ABC):
    __id_count = 0
    __total_users = 0

    def __init__(self, name=None, contact_info=None):
        User.__id_count += 1
        User.__total_users += 1

        self.__name = name
        self.__contact_info = contact_info
        self.__user_id = self.generate_unique_id()

    @property
    def user_id(self):
        return self.__user_id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, val):
        self.__name = val

    @property
    def contact_info(self):
        return self.__contact_info

    @contact_info.setter
    def contact_info(self, val):
        self.__contact_info = val

    @classmethod
    def get_total_users(cls):
        return cls.__total_users

    @staticmethod
    def generate_unique_id():
        return "U-" + str(User.__id_count)

    @abstractmethod
    def display_dashboard(self):
        pass

    @abstractmethod
    def can_borrow_books(self):
        pass