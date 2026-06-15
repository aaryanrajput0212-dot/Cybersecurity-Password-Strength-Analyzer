from datetime import datetime

def log_activity(func):

    def wrapper(*args, **kwargs):

        print("\n[LOG]", datetime.now())
        return func(*args, **kwargs)

    return wrapper