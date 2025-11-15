from dataclasses import dataclass

@dataclass(frozen=True)
class CoffeeOrder:
    base: str
    size: str
    milk: str
    syrups: tuple[str, ...]
    sugar: int
    iced: bool
    price: float
    description: str


    def __str__(self) -> str:
        return self.description or f"{self.base} ({self.price})"
    
class CoffeeOrderBuilder:
    BASE_PRICES = {
        'espresso': 200,
        'americano': 250,
        'latte': 300,
        'cappuccino': 320,
    }

    SIZE_MULTIPLIER = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4,
    }

    MILK_PRICES = {
        "none": 0,
        "whole": 30,
        "skim": 30,
        "oat": 60,
        "soy": 50,
    }

    SYRUP_PRICE = 40
    ICE_FEE = 0.2
    MAX_SYRUPS = 4
    MAX_SUGAR = 5

    def __init__(self) -> None:
        self.base: str | None = None
        self.size: str | None = None
        self.milk: str = "none"
        self.syrups: list[str] = []
        self.sugar: int = 0
        self.iced: bool = False

    def set_base(self, base: str) -> "CoffeeOrderBuilder":
        if base not in self.BASE_PRICES:
            raise ValueError("Ошибка: база выбрана неверно")
        self.base = base
        return self
    
    def set_size(self, size: str) -> "CoffeeOrderBuilder":
        if size not in self.SIZE_MULTIPLIER:
            raise ValueError("Ошибка: размер указан неверно")
        self.size = size
        return self
    
    def set_milk(self, milk: str) -> "CoffeeOrderBuilder":
        if milk not in self.MILK_PRICES:
            raise ValueError("Ошибка: тип молока указан неверно")
        self.milk = milk
        return self
    
    def add_syrup(self, name: str) -> "CoffeeOrderBuilder":
        if len(self.syrups) >= self.MAX_SYRUPS:
            raise ValueError("Ошибка: максимум 4 сиропа")
        if name not in self.syrups:
            self.syrups.append(name)
        return self
    
    def set_sugar(self, teaspoons: int) -> "CoffeeOrderBuilder":
        if not (0 <= teaspoons <= self.MAX_SUGAR):
            raise ValueError("Ошибка: угроза диабета")
        self.sugar = teaspoons
        return self
    
    def set_iced(self, iced: bool = True) -> "CoffeeOrderBuilder":
        self.iced = iced
        return self
    
    def clear_extras(self) -> "CoffeeOrderBuilder":
        self.milk = "none"
        self.syrups = []
        self.sugar = 0
        self.iced = False
        return self
    
    def build(self) -> CoffeeOrder:
        if not self.base:
            raise ValueError("Укажите базу")
        if not self.size:
            raise ValueError("Укажите размер")
        
        base_price = self.BASE_PRICES[self.base]
        price = (
            base_price * self.SIZE_MULTIPLIER[self.size]
            + self.MILK_PRICES[self.milk]
            + len(self.syrups) * self.SYRUP_PRICE
            + (self.ICE_FEE if self.iced else 0)
        )

        parts: list[str] = [f"{self.size} {self.base}"]
        if self.milk != "none":
            parts.append(f"с {self.milk} молоком")
        if self.syrups:
            parts.append("+" + ", ".join(self.syrups))
        if self.iced:
            parts.append("(со льдом)")
        if self.sugar:
            parts.append(f"{self.sugar} ч.л. сахара")
        desc = " ".join(parts)

        return CoffeeOrder(
            base=self.base,
            size=self.size,
            milk=self.milk,
            syrups=tuple(self.syrups),
            sugar=self.sugar,
            iced=self.iced,
            price=price,
            description=desc,
        )(
            base=self.base,
            size=self.size,
            milk=self.milk,
            syrups=tuple(self.syrups),
            sugar=self.sugar,
            iced=self.iced,
            price=price,
            description=desc,
        )
    


coffee = CoffeeOrderBuilder()
order1 = (
    coffee.set_base("espresso")
    .set_size("medium")
    .set_milk("oat")
    .add_syrup("vanilla")
    .set_sugar(2)
    .set_iced()
    .build()
)
assert isinstance(order1, CoffeeOrder)
assert order1.price > 0
assert order1.syrups == ("vanilla",)

order2 = coffee.set_milk("none").add_syrup("caramel").build()
assert order1.milk == "oat"
assert order2.milk == "none"
assert order1 != order2

try:
    CoffeeOrderBuilder().set_size("small").build()
    assert False
except ValueError:
    pass

try:
    CoffeeOrderBuilder().set_base("espresso").build()
    assert False
except ValueError:
    pass

try:
    CoffeeOrderBuilder().set_base("espresso").set_size("small").set_sugar(10)
    assert False
except ValueError:
    pass