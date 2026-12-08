
class Plant:
    def __init__(self, espece: str, height: float, time: int) -> None:
        self.espece = espece
        self.height = height
        self.time = time

    def show(self) -> None:
        print(f"{self.espece}: {self.height}cm, {self.time} days old")

    def grow(self, amount: float) -> None:
        self.height = round(self.height + amount,1)

    def age(self) -> None:
        self.time += 1

print("=== Garden Plant Growth ===")
rose = Plant("Rose", 25.0, 30)
rose.show()
startingsize = rose.height
for  day in range(1,8):
    print(f"=== Day {day} ===")
    rose.grow(0.8)
    rose.age()
    rose.show()

print(f"Growth this week: {round(rose.height-startingsize,1)} cm")

