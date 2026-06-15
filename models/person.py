from abc import ABC, abstractmethod

class Person(ABC):

    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    @abstractmethod
    def display_details(self):
        pass