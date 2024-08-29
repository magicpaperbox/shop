import loved_items
import basket
import products
from products import CLOTHES, Cloth
import users


def title(title_input: str):
    print("-" * len(title_input))
    print("\033[1m" + title_input.upper() + ":" + "\033[0;0m")
    print("")


def show_main_menu():
    while True:
        if users.is_logged_in():
            show_main_menu_logged_in()
        else:
            show_main_menu_not_logged_in()


def main():
    print("Welcome to the Shopping Center!")
    show_main_menu()


def show_categories():
    title("categories")
    categories = []
    for index, cat in enumerate(CLOTHES):
        categories.append(cat)
        print(f"{index + 1}. {cat.capitalize()}")

    choice = input("Choose a category number:")
    category_index = int(choice) - 1
    show_products_in_category(categories[category_index])


def show_product(picked_item: Cloth):
    price = picked_item.price
    size = picked_item.sizes
    color = picked_item.color
    is_available = "Yes" if picked_item.amount > 0 else "No"
    is_loved = "💗" if loved_items.is_loved(picked_item.name) else ""

    title(picked_item.name)
    print(f"price: {price}")
    print(f"size: {", ".join(size)}")
    print(f"color: {color}")
    print(f"available: {is_available}")
    print(is_loved)

    action = input("Click 'l' to like 'd' to dislike or click 'o' to add to cart.\n")
    if action == "l":
        loved_items.user_wants_to_like(picked_item.name)
    if action == "d":
        loved_items.user_no_like(picked_item.name)
    if action == "o":
        basket.add_to_cart(picked_item.name)


def show_products_in_category(category_name: str):
    title(category_name)
    clothes = CLOTHES[category_name]

    for index, item in enumerate(clothes):
        is_loved = "💗" if loved_items.is_loved(item.name) else ""
        print(f"{index + 1}. {item.name} {is_loved}")
    choice = input("Pick a product number:")
    for index, item in enumerate(clothes):
        if choice == str(index + 1):
            show_product(item)


def show_basket():
    title("cart")
    basket_items = basket.get_items()
    summary = 0
    for index, item in enumerate(basket_items):
        summary += (products.find_product_by_name(item.product).price * item.order_amount)
        print(f"{index + 1}. {item.product} x {item.order_amount}")
    summary = discount(summary)
    print(f"Total: {summary}$")

    action = input("To change amount press number, then '+' or '-'.")
    if action.endswith("+"):
        index = int(action.strip("+")) - 1
        chosen_item = basket_items[index]
        basket.add_to_cart(chosen_item.product)
        show_basket()
    elif action.endswith("-"):
        index = int(action.strip("-")) - 1
        chosen_item = basket_items[index]
        basket.remove_from_cart(chosen_item.product)
        show_basket()


def show_liked():
    title("liked")
    for category in CLOTHES:
        for item in CLOTHES[category]:
            if loved_items.is_loved(item.name):
                print("- " + item.name.capitalize())
    print("")


def show_coupons():
    title("coupons")
    print("Spend 1000$ get 5% discount! (unlimited)")


def discount(total):
    if total >= 1000:
        return 0.95 * total
    else:
        return total


def show_user_account():
    title("user account")
    current_user = users.get_current_user()

    login = current_user.login
    email = current_user.email
    address = current_user.address
    print(f"Login: {login}")
    print(f"Email: {email}")
    print(f"Address: {address}")


def show_create_account_view():
    title("create account")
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
    title("login")
    ask_login = input("Enter username:")
    success = users.login(ask_login)
    if success:
        print(f"Welcome back {users.get_current_user().name}!")
        print("")
    else:
        print("Incorrect login, try again")
        print("")


def show_main_menu_logged_in():
    title("main menu")
    print("1. Account")
    print("2. Products")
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
        show_basket()
    if choice == "4":
        show_liked()
    if choice == "5":
        show_coupons()
    if choice == "6":
        users.logout()
    if choice == "0":
        show_main_menu_logged_in()


def show_main_menu_not_logged_in():
    title("main menu")
    print("1. Login")
    print("2. Create account")
    print("3. Products")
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
