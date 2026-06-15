class Password:

    def __init__(self, password_text):
        self.password_text = password_text
        self.length = len(password_text)

    def __str__(self):
        return self.password_text

    def __len__(self):
        return self.length