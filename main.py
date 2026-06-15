from services.analyzer import PasswordAnalyzer
from services.scanner import VulnerabilityScanner
from services.generator import PasswordGenerator
from services.user_service import UserService
from services.history_service import HistoryService
from services.report import ReportGenerator
while True:

    print("\n===== MENU =====")
    print("1. Register User")
    print("2. Login User")
    print("3. Analyze Password")
    print("4. Generate Password")
    print("5. View History")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        UserService.register_user()

    elif choice == "2":

        UserService.login_user()

    elif choice == "3":
        password = input("Enter Password: ")
        score = PasswordAnalyzer.analyze(password)
        strength = PasswordAnalyzer.get_strength(score)
        print("Score:", score)
        print("Strength:", strength)
        if VulnerabilityScanner.scan(password):
            print("Weak Password Detected")
        else:
            print("Password Safe")
        HistoryService.add_record(
            password,
            score,
            strength)
        ReportGenerator.generate_report(
            password,
            score,
            strength
            )

    elif choice == "4":

        print(

        PasswordGenerator.generate()
    )

    elif choice == "5":
        HistoryService.view_history()
    elif choice == "6":
        break