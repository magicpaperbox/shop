class Cloth:
    def __init__(self, name: str, sizes: list[str], color: str, amount: int, price: int):
        self.name = name
        self.sizes = sizes
        self.color = color
        self.amount = amount
        self.price = price


_CLOTHES: dict[str, list[Cloth]] = {

    "dress": [
        Cloth(name="cute blue dress", sizes=["S", "M", "L"], color="blue", amount=20, price=100),
        Cloth(name="dotted dress", sizes=["M", "L"], color="black and white", amount=30, price=130)
    ],

    "skirt": [
        Cloth(name="short plated skirt", sizes=["XS", "S", "XL"], color="black", amount=50, price=70),
        Cloth(name="long flower skirt", sizes=["M"], color="yellow", amount=5, price=110)
    ]
}


def find_by_name(cloth_name: str) -> Cloth:
    for category in _CLOTHES:
        for cloth in _CLOTHES[category]:
            if cloth.name == cloth_name:
                return cloth
    raise ValueError(f"Cloth {cloth_name} not found!")
