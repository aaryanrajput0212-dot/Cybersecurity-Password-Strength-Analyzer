import json
import os
from datetime import datetime

class HistoryService:

    FILE_PATH = "data/history.json"

    @classmethod
    def load_history(cls):

        if not os.path.exists(cls.FILE_PATH):
            return []

        with open(cls.FILE_PATH, "r") as file:
            return json.load(file)

    @classmethod
    def save_history(cls, history):

        with open(cls.FILE_PATH, "w") as file:
            json.dump(history, file, indent=4)

    @classmethod
    def add_record(cls, password, score, strength):

        history = cls.load_history()

        record = {
            "password": password,
            "score": score,
            "strength": strength,
            "date": str(datetime.now())
        }

        history.append(record)

        cls.save_history(history)

    @classmethod
    def view_history(cls):

        history = cls.load_history()

        if not history:
            print("No History Found")
            return

        for record in history:

            print("\n----------------")
            print("Password :", record["password"])
            print("Score    :", record["score"])
            print("Strength :", record["strength"])
            print("Date     :", record["date"])