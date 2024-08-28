class User:
    def __init__(self, login: str, name: str, email: str, address: str):
        self.login = login
        self.name = name
        self.email = email
        self.address = address


# private
_REGISTERED_USERS = {
    "admin": User("admin", "Ania", "ania@op.pl", "Bydgoszcz"),
    "adin": User("adin", "Zosia", "zosiaktosia@gmail.com", "Warszawa")
}

# private
_CURRENT_USER: User | None = None


def is_logged_in() -> bool:
    return _CURRENT_USER is not None


def get_current_user() -> User:
    if _CURRENT_USER is None:
        raise ValueError("You are not logged in")
    return _CURRENT_USER


def is_email_used(email):
    for user in _REGISTERED_USERS.values():
        if user.email == email:
            return True
    return False


def register(login_input: str, name: str, email: str, address: str) -> bool:
    if login_input not in _REGISTERED_USERS and not is_email_used(email):
        _REGISTERED_USERS[login_input] = User(login_input, name, email, address)
        return True
    else:
        return False


def login(login_input):
    if login_input in _REGISTERED_USERS:
        global _CURRENT_USER
        _CURRENT_USER = _REGISTERED_USERS[login_input]
        return True
    else:
        return False


def logout():
    global _CURRENT_USER
    _CURRENT_USER = None


__all__ = ["login", "is_logged_in", "get_current_user", "User", "logout"]
