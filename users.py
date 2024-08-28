class User:
    def __init__(self, username: str, address: str):
        self.username = username
        self.address = address


CURRENT_USER = User("Ania", "Bydgoszcz")


def is_logged_in():
    return CURRENT_USER is not None


def get_current_user():
    return CURRENT_USER
