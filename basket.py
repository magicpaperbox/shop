import users


class Cart:
    def __init__(self, product: str, order_amount: int):
        self.product = product
        self.order_amount = order_amount


_BASKET: dict[str, list[Cart]] = {
    "admin": [
        Cart("cute blue dress", 1)
    ]
}


def add_to_cart(product):
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        if logged_user in _BASKET:
            for picked in _BASKET[logged_user]:
                if picked.product == product:
                    picked.order_amount += 1
                    return
            _BASKET[logged_user].append(Cart(product, 1))
        else:
            _BASKET[logged_user] = [Cart(product, 1)]


def remove_from_cart(product):
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        if logged_user in _BASKET:
            for picked in _BASKET[logged_user]:
                if picked.product == product:
                    if picked.order_amount > 1:
                        picked.order_amount -= 1
                        return
                    elif picked.order_amount == 1:
                        _BASKET[logged_user].remove(picked)
                        return


def get_items():
    user = users.get_current_user().login
    return _BASKET[user]

