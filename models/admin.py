from models.person import Person

class Admin(Person):

    def __init__(self, user_id, name, email):
        super().__init__(user_id, name, email)

    def display_details(self):
        print("\nAdmin Details")
        print("ID:", self.user_id)
        print("Name:", self.name)