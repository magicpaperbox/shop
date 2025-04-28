import users


class ShoppingCartItem:
    def __init__(self, cloth: str, order_amount: int):
        self.cloth = cloth
        self.order_amount = order_amount


_SHOPPING_CARTS: dict[str, list[ShoppingCartItem]] = {
    "admin": [
        ShoppingCartItem("cute blue dress", 1)
    ]
}


def add_to_cart(cloth: str) -> None:
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        if logged_user in _SHOPPING_CARTS:
            for picked in _SHOPPING_CARTS[logged_user]:
                if picked.cloth == cloth:
                    picked.order_amount += 1
                    return
            _SHOPPING_CARTS[logged_user].append(ShoppingCartItem(cloth, 1))
        else:
            _SHOPPING_CARTS[logged_user] = [ShoppingCartItem(cloth, 1)]


def remove_from_cart(cloth: str) -> None:
    if users.is_logged_in():
        logged_user = users.get_current_user().login
        if logged_user in _SHOPPING_CARTS:
            for picked in _SHOPPING_CARTS[logged_user]:
                if picked.cloth == cloth:
                    if picked.order_amount > 1:
                        picked.order_amount -= 1
                        return
                    elif picked.order_amount == 1:
                        _SHOPPING_CARTS[logged_user].remove(picked)
                        return
        #jak ktos ma pusty koszyk to go tez usunac?

def get_items():
    user = users.get_current_user().login
    return _SHOPPING_CARTS[user]

