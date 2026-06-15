import json
import os

class UserService:

    FILE_PATH = "data/users.json"

    @classmethod
    def load_users(cls):

        if not os.path.exists(cls.FILE_PATH):
            return []

        with open(cls.FILE_PATH, "r") as file:
            return json.load(file)

    @classmethod
    def save_users(cls, users):

        with open(cls.FILE_PATH, "w") as file:
            json.dump(users, file, indent=4)

    @classmethod
    def register_user(cls):

        users = cls.load_users()

        user_id = input("Enter User ID: ")
        name = input("Enter Name: ")
        email = input("Enter Email: ")

        user = {
            "user_id": user_id,
            "name": name,
            "email": email
        }

        users.append(user)

        cls.save_users(users)

        print("\nUser Registered Successfully")

    @classmethod
    def login_user(cls):

        users = cls.load_users()

        user_id = input("Enter User ID: ")

        for user in users:

            if user["user_id"] == user_id:
                
                print(f"\nWelcome {user['name']}")
                return

        print("User Not Found")