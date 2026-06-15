import re

class PasswordAnalyzer:

    @staticmethod
    def analyze(password):

        score = 0

        if len(password) >= 8:
            score += 20

        if re.search(r"[A-Z]", password):
            score += 20

        if re.search(r"[a-z]", password):
            score += 20

        if re.search(r"\d", password):
            score += 20

        if re.search(r"[!@#$%^&*]", password):
            score += 20

        return score

    @staticmethod
    def get_strength(score):

        if score <= 20:
            return "Very Weak"

        elif score <= 40:
            return "Weak"

        elif score <= 60:
            return "Moderate"

        elif score <= 80:
            return "Strong"

        else:
            return "Very Strong"