from datetime import datetime
import users


class Loved:
    def __init__(self, product: str, user: str, date: datetime):
        self.product = product
        self.user = user
        self.date = date


_LOVED_PRODUCTS = [
    Loved("dotted dress", "admin", datetime.now())
]


def is_loved(product: str) -> bool:
    if not users.is_logged_in():
        return False
    else:
        logged_user = users.get_current_user().login
        for loved in _LOVED_PRODUCTS:
            if logged_user == loved.user:
                if product == loved.product:
                    return True
        return False
