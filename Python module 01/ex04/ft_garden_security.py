class Plant:
    def __init__(self, espece: str, height: float, time: int) -> None:
        self._espece = espece
        self._height = height
        self._time = time

    def show(self) -> None:
        print(f"{self._espece}: {self._height}cm, {self._time} days old")

    def grow(self, amount: float) -> None:
        self._height = round(self._height + amount,1)

    def age(self) -> None:
        self._time += 1

    def set_height(self, height: int)->None:
        if height < 0:
            print(f"{self._espece}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {int(self._height)}cm")

    def set_age(self, time: int)->None:
        if time < 0:
            print(f"{self._espece}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._time = time
            print(f"Age updated: {self._time} days")
    def get_height(self)-> None:
        return self._height
    
    def get_age(self)-> None:
        return self._time



print("=== Garden Security System ===")
rose = Plant("Rose", 15.0, 10)
print(f"Plant created:", end=" ")
rose.show()
rose.set_height(25.0)
rose.set_age(30)
rose.set_height(-30.0)
rose.set_age(-25)
floatage = float(rose.get_height())
print(f"Current state: Rose: {floatage}cm, {rose.get_age()} days old")