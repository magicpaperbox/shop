import loved_items
from products import CLOTHES, Cloth
import users


def main_menu():
    while True:
        if users.is_logged_in():
            main_menu_logged_in()
        else:
            main_menu_not_logged_in()


def main():
    print("Welcome to the Shopping Center!")
    main_menu()


def products():
    categories = []
    for index, cat in enumerate(CLOTHES):
        categories.append(cat)
        print(f"{index + 1}. {cat.capitalize()}")

    choice = input("Choose a category number:")
    category_index = int(choice) - 1
    category(categories[category_index])


def product(picked_item: Cloth):
    price = picked_item.price
    size = picked_item.sizes
    color = picked_item.color
    is_avaliable = "Yes" if picked_item.amount > 0 else "No"
    is_loved = "💗" if loved_items.is_loved(picked_item.name) else ""
    print("")
    print("\033[1m" + picked_item.name.capitalize() + "\033[0;0m")
    print(f"price: {price}")
    print(f"size: {", ".join(size)}")
    print(f"color: {color}")
    print(f"avaliable: {is_avaliable}")
    print(is_loved)


def category(category_name: str):
    clothes = CLOTHES[category_name]

    for index, item in enumerate(clothes):
        is_loved = "💗" if loved_items.is_loved(item.name) else ""
        print(f"{index + 1}. {item.name} {is_loved}")
    choice = input("Pick a product number:")
    for index, item in enumerate(clothes):
        if choice == str(index + 1):
            product(item)


def basket():
    print("404 not found")


def show_liked():
    for category in CLOTHES:
        for item in CLOTHES[category]:
            if loved_items.is_loved(item.name):
                print(item.name.capitalize())


def coupons():
    print("404 not found")


def user_account():
    current_user = users.get_current_user()

    login = current_user.login
    email = current_user.email
    address = current_user.address
    print(f"Login: {login}")
    print(f"Email: {email}")
    print(f"Address: {address}")


def create_account():
    create_login = input("Enter username:")
    create_name = input("Enter your name:")
    add_email = input("Enter you email address:")
    create_address = input("Enter your address:")
    created = users.register(create_login, create_name, add_email, create_address)
    if created:
        print("Your account has been successfully created! You can login now.")
        login()
    else:
        print("This username or email already exists. Please enter another username or email.")


def login():
    ask_login = input("Enter username:")
    success = users.login(ask_login)
    if success:
        print(f"Welcome back {users.get_current_user().name}!")
    else:
        print("Incorrect login, try again")


def main_menu_logged_in():
    print("1. Account")
    print("2. Products")
    print("3. Shopping cart")
    print("4. Favorite")
    print("5. Your coupons")
    print("6. Log out")
    print("0. Exit")

    choice = input("Enter a number:")
    if choice == "1":
        user_account()
    if choice == "2":
        products()
    if choice == "3":
        basket()
    if choice == "4":
        show_liked()
    if choice == "5":
        coupons()
    if choice == "6":
        users.logout()
    if choice == "0":
        main_menu_logged_in()


def main_menu_not_logged_in():
    print("1. Login")
    print("2. Create account")
    print("3. Products")

    choice = input("Enter a number:")
    if choice == "1":
        login()
    if choice == "2":
        create_account()
    if choice == "3":
        products()
    if choice == "0":
        main_menu_not_logged_in()


if __name__ == '__main__':
    main()
