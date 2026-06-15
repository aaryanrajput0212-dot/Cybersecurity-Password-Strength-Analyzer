import csv
import os

class ReportGenerator:

    FILE_PATH = "exports/reports.csv"

    @classmethod
    def generate_report(cls, password, score, strength):

        file_exists = os.path.exists(cls.FILE_PATH)

        with open(cls.FILE_PATH, "a", newline="") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Password",
                    "Score",
                    "Strength"
                ])

            writer.writerow([
                password,
                score,
                strength
            ])

        print("CSV Report Generated Successfully")