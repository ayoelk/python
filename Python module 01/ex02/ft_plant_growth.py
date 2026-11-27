
class Plant:
    def __init__(self, espece: str, height: float, time: int) -> None:
        self.espece = espece
        self.height = height
        self.time = time

    def show(self) -> None:
        print(f"{self.espece}: {self.height}cm, {self.time} days old")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()

