from datetime import datetime
import users


class LovedCloth:
    def __init__(self, cloth: str, user: str, date: datetime):
        self.cloth = cloth
        self.user = user
        self.date = date


_LOVED_CLOTHES: list[LovedCloth] = [
    LovedCloth("dotted dress", "admin", datetime.now())
]


def love_cloth(cloth: str):
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        _LOVED_CLOTHES.append(LovedCloth(cloth, logged_user, datetime.now()))
    else:
        print("You need to login first.")


def no_longer_love_cloth(cloth: str):
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        for loved in _LOVED_CLOTHES:
            if loved.user == logged_user and loved.cloth == cloth:
                _LOVED_CLOTHES.remove(loved)
                break


def is_loved(cloth: str) -> bool:
    if not users.is_logged_in():
        return False
    else:
        logged_user = users.get_current_user().login
        for loved in _LOVED_CLOTHES:
            if logged_user == loved.user and cloth == loved.cloth:
                return True
        return False
