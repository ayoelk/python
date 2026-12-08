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

print("=== Plant Factory Output ===")
rose = Plant("Rose", 25.0, 30)
Oak = Plant("Oak", 200.0, 365)
Cactus = Plant("Cactus", 5.0, 90)
Sunflower = Plant("Sunflower", 80.0, 45)
Fern = Plant("Fern", 15.0, 120)
startingsize = rose.height
print(f"created:", end=" ")
rose.show()
print(f"created:", end=" ")
Oak.show()
print(f"created:", end=" ")
Cactus.show()
print(f"created:", end=" ")
Sunflower.show()
print(f"created:", end=" ")
Fern.show()
