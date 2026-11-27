
def ft_garden_intro(plant: str, height: int, Age: int)->None:
    print("=== Welcome to My Garden ===")
    print("Plant:", plant)
    print(f"Height: {height}cm")
    print("Age:", Age, "days")
    print("=== End of Program ===")


if __name__ == "__main__":
    plant = "Rose"
    height = 25
    Age = 30
    ft_garden_intro(plant,height,Age)
