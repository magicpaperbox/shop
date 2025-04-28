from clothes import Cloth
import loved_clothes
import shopping_cart
import clothes
import users
from database import prepare_database

BOLD_TEXT = "\033[1m"
RESET_TEXT = "\033[0;0m"

def render_header(header_name: str):
    print("-" * len(header_name))
    print(BOLD_TEXT + header_name.upper() + ":" + RESET_TEXT)
    print("")


def show_main_menu():
    while True:
        if users.is_logged_in():
            show_main_menu_logged_in()
        else:
            show_main_menu_not_logged_in()


def main():
    print("Welcome to the Shopping Center!")
    prepare_database()
    show_main_menu()


def show_categories():
    render_header("categories")
    categories = clothes.find_all_categories()
    for index, cat in enumerate(categories):
        print(f"{index + 1}. {cat.capitalize()}")

    choice = input("Choose a category number:")
    category_index = int(choice) - 1
    show_clothes_in_category(categories[category_index])


def show_cloth(picked_item: Cloth):
    price = picked_item.price
    size = picked_item.sizes
    color = picked_item.color
    is_available = "Yes" if picked_item.amount > 0 else "No"
    is_loved = "💗" if loved_clothes.is_loved(picked_item.name) else ""

    render_header(picked_item.name)
    print(f"price: {price}")
    print(f"size: {", ".join(size)}")
    print(f"color: {color}")
    print(f"available: {is_available}")
    print(is_loved)

    action = input("Click 'l' to like 'd' to dislike or click 'o' to add to cart. Click 'x' to go back.\n")
    if action == "l":
        loved_clothes.love_cloth(picked_item.name)
    if action == "d":
        loved_clothes.no_longer_love_cloth(picked_item.name)
    if action == "o":
        shopping_cart.add_to_cart(picked_item.name)
    if action == "x":
        category = picked_item.category
        show_clothes_in_category(category)

def show_clothes_in_category(category_name: str):
    render_header(category_name)
    clothes_in_category = clothes.find_by_category(category_name)

    for index, item in enumerate(clothes_in_category):
        is_loved = "💗" if loved_clothes.is_loved(item.name) else ""
        print(f"{index + 1}. {item.name} {is_loved}")
    choice = input("Pick an item number or 'x' to go back.:")
    if choice == "x":
        show_categories()
    else:
        for index, item in enumerate(clothes_in_category):
            if choice == str(index + 1):
                show_cloth(item)



def show_shopping_cart():
    render_header("cart")
    shopping_cart_items = shopping_cart.get_items()
    summary = 0
    for index, item in enumerate(shopping_cart_items):
        summary += clothes.find_by_name(item.cloth).price * item.order_amount
        print(f"{index + 1}. {item.cloth} x {item.order_amount}")
    summary = discount(summary)
    print(f"Total: {summary}$")

    action = input("To change amount press number, then '+' or '-'.")
    if action.endswith("+"):
        index = int(action.strip("+")) - 1
        chosen_item = shopping_cart_items[index]
        shopping_cart.add_to_cart(chosen_item.cloth)
        show_shopping_cart()
    elif action.endswith("-"):
        index = int(action.strip("-")) - 1
        chosen_item = shopping_cart_items[index]
        shopping_cart.remove_from_cart(chosen_item.cloth)
        show_shopping_cart()


def show_loved():
    render_header("loved")
    all_clothes = clothes.find_all()
    for cloth in all_clothes:
        if loved_clothes.is_loved(cloth.name):
            print("- " + cloth.name.capitalize())
    print("")


def show_coupons():
    render_header("coupons")
    print("Spend 1000$ get 5% discount! (unlimited)")


def discount(total: int) -> int:
    if total >= 1000:
        return int(0.95 * total)
    else:
        return total


def show_user_account():
    render_header("user account")
    current_user = users.get_current_user()

    login = current_user.login
    email = current_user.email
    address = current_user.address
    print(f"Login: {login}")
    print(f"Email: {email}")
    print(f"Address: {address}")


def show_create_account_view():
    render_header("create account")
    create_login = input("Enter username:")
    create_name = input("Enter your name:")
    add_email = input("Enter you email address:")
    create_address = input("Enter your address:")
    created = users.register(create_login, create_name, add_email, create_address)
    if created:
        print("Your account has been successfully created! You can login now.")
        show_login_view()
    else:
        print("This username or email already exists. Please enter another username or email.")


def show_login_view():
    render_header("login")
    ask_login = input("Enter username:")
    success = users.login(ask_login)
    if success:
        print(f"Welcome back {users.get_current_user().name}!")
        print("")
    else:
        print("Incorrect login, try again")
        print("")


def show_main_menu_logged_in():
    render_header("main menu")
    print("1. Account")
    print("2. Clothes")
    print("3. Shopping cart")
    print("4. Favorite")
    print("5. Your coupons")
    print("6. Log out")
    print("0. Exit")

    choice = input("Enter a number:")
    print("")
    if choice == "1":
        show_user_account()
    if choice == "2":
        show_categories()
    if choice == "3":
        show_shopping_cart()
    if choice == "4":
        show_loved()
    if choice == "5":
        show_coupons()
    if choice == "6":
        users.logout()
    if choice == "0":
        show_main_menu_logged_in()


def show_main_menu_not_logged_in():
    render_header("main menu")
    print("1. Login")
    print("2. Create account")
    print("3. Clothes")
    print("")
    choice = input("Enter a number:")
    if choice == "1":
        show_login_view()
    if choice == "2":
        show_create_account_view()
    if choice == "3":
        show_categories()
    if choice == "0":
        show_main_menu_not_logged_in()


if __name__ == '__main__':
    main()
