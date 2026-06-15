from models.person import Person

class User(Person):

    def __init__(self, user_id, name, email):
        super().__init__(user_id, name, email)

        self.password_history = []
        self.security_score = 0

    def display_details(self):
        print("\nUser Details")
        print("ID:", self.user_id)
        print("Name:", self.name)
        print("Email:", self.email)