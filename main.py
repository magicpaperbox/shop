from products import CLOTHES, Cloth


def main():
    print("Welcome to the Shopping Center!")
    main_menu()


def products():
    categories = []
    for index, cat in enumerate(CLOTHES):
        categories.append(cat)
        print(f"{index+1}. {cat.capitalize()}")

    choice = input("Choose a category number:")
    category_index = int(choice) - 1
    category(categories[category_index])


def product(picked_item: Cloth):
    price = picked_item.price
    size = picked_item.sizes
    color = picked_item.color
    is_avaliable = "Yes" if picked_item.amount > 0 else "No"
    is_loved = "💗" if picked_item.loved else ""
    print("")
    print("\033[1m" + picked_item.name.capitalize() + "\033[0;0m")
    print(f"price: {price}")
    print(f"size: {size}")
    print(f"color: {color}")
    print(f"avaliable: {is_avaliable}")
    print(is_loved)


def category(category_name: str):
    clothes = CLOTHES[category_name]

    for index, item in enumerate(clothes):
        is_loved = "💗" if item.loved else ""
        print(f"{index + 1}. {item.name} {is_loved}")
    choice = input("Pick a product number:")
    for index, item in enumerate(clothes):
        if choice == str(index + 1):
            product(item)


def basket():
    print("404 not found")


def liked():
    print("404 not found")


def coupons():
    print("404 not found")


def main_menu():
    print("1. Products")
    print("2. Shopping cart")
    print("3. Favorite")
    print("4. Your coupons")
    print("0. Exit")
    choice = input("Enter a number to choose:")
    if choice == "1":
        products()
    if choice == "2":
        basket()
    if choice == "3":
        liked()
    if choice == "4":
        coupons()
    if choice == "0":
        main_menu()


if __name__ == '__main__':
    main()
