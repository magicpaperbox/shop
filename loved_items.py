from datetime import datetime
from typing import List

import users


class Loved:
    def __init__(self, product: str, user: str, date: datetime):
        self.product = product
        self.user = user
        self.date = date


_LOVED_PRODUCTS: list[Loved] = [
    Loved("dotted dress", "admin", datetime.now())
]


def user_wants_to_like(product: str):
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        _LOVED_PRODUCTS.append(Loved(product, logged_user, datetime.now()))
    else:
        print("You need to login first.")


def user_no_like(product: str):
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        for loved in _LOVED_PRODUCTS:
            if loved.user == logged_user and loved.product == product:
                _LOVED_PRODUCTS.remove(loved)
                break


def is_loved(product: str) -> bool:
    if not users.is_logged_in():
        return False
    else:
        logged_user = users.get_current_user().login
        for loved in _LOVED_PRODUCTS:
            if logged_user == loved.user and product == loved.product:
                return True
        return False
