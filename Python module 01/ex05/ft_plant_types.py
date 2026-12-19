class Plant:
    def __init__(self, espece: str, height: float, time: int) -> None:
        self._espece = espece
        self._height = height
        self._time = time

    def show(self) -> None:
        print(f"{self._espece}: {self._height}cm, {self._time} days old")

    def grow(self, amount: float) -> None:
        self._height = round(self._height + amount, 1)

    def age(self) -> None:
        self._time += 1

    def set_height(self, height: int) -> None:
        if height < 0:
            print(f"{self._espece}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {int(self._height)}cm")

    def set_age(self, time: int) -> None:
        if time < 0:
            print(f"{self._espece}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._time = time
            print(f"Age updated: {self._time} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._time


class Flower(Plant):

    def __init__(self, espece: str, height: float,
                 time: int, color: str) -> None:
        super().__init__(espece, height, time)
        self._color = color
        self._bloom = 0

    def bloom(self) -> None:
        self._bloom = 1

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloom == 1:
            print(f"{self._espece} is blooming beautifully!")
        else:
            print(f"{self._espece} has not bloomed yet")


class Tree(Plant):
    def __init__(self, espece: str, height: float,
                 time: int, trunk_diameter: float) -> None:
        super().__init__(espece, height, time)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self._espece} now produces a shade of"
              f" {self._height}cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, espece: str, height: float,
                 time: int, harvest_season: str) -> None:
        super().__init__(espece, height, time)
        self._nutritional_value = 0
        self._harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")

    def grow(self, amount: float) -> None:
        super().grow(amount)
        self._nutritional_value = self._nutritional_value + 1

    def age(self) -> None:
        super().age()
        self._nutritional_value = self._nutritional_value


print("=== Garden Plant Types ===")
print("=== Flower")
rose = Flower("Rose", 15.0, 10, "red")
rose.show()
print("[asking the rose to bloom]")
rose.bloom()
rose.show()

print("=== Tree")
tree = Tree("Oak", 200.0, 365, 5.0)
tree.show()
print("[asking the oak to produce shade]")
tree.produce_shade()

print("=== Vegetable")
Tomato = Vegetable("Tomato", 5.0, 10, "April")
Tomato.show()
print("[make tomato grow and age for 20 days]")
for day in range(1, 21):
    Tomato.grow(2.1)
    Tomato.age()
Tomato.show()
