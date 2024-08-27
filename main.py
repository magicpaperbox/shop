CLOTHES = {
    "dress": [
        "cute blue dress",
        "dotted dress"
    ],
    "skirt": [
        "short plated skirt",
        "long flower skirt"
    ]
}


def main():
    print("Witaj w Świecie Zakupów")
    main_menu()


def products():
    print("1. Sukienki")
    print("2. Spódnice")
    choice = input("Wybierz numer kategorii:")
    if choice == "1":
        category("dress")
    if choice == "2":
        category("skirt")


def product(picked_item):
    size = "Out of stock"
    print("")
    print("\033[1m" + picked_item.capitalize() + "\033[0;0m")
    print(f"size: {size}")



def category(category_name):
    clothes = CLOTHES[category_name]

    for index, item in enumerate(clothes):
        print(f"{index + 1}. {item}")
    choice = input("Wybierz numer produktu:")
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
    print("1. Produkty")
    print("2. Koszyk")
    print("3. Ulubione")
    print("4. Twoje kupony")
    print("0. Wyjdź")
    choice = input("Wpisz numer aby wybrać:")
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
