class VulnerabilityScanner:

    weak_passwords = [
        "123456",
        "password",
        "admin",
        "qwerty"
    ]

    @classmethod
    def scan(cls, password):

        if password.lower() in cls.weak_passwords:
            return True

        return False