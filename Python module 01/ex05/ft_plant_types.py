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
    
class Flower(Plant):

    def __init__(self, espece: str, height: float, time: int,color: str, bloom: str) -> None:
        super().__init__(espece, height, time)
        self._color = color
        self._bloom = bloom

    def bloom(self)->None:
        self._bloom = 1
        self.show()

     def show(self) -> None:
            super().show() 
            print(f"Color: {self._color}")
            if self.bloom == 1:
                print("Rose is blooming beautifully!")
            else:
                print("Rose has not bloomed yet")

class Tree(Plant):
	def	__init__(self, espece: str, height: float, time: int, trunk_diameter:float ) -> None:
		super().__init__(espece, height, time)
		self._trunk_diameter = trunk_diameter 

	def	produce_shade(self)-> None:
		print(f"Tree {self._espece} now produces a shade of {self._height}cm long and {self._trunk_diameter}cm wide.")

	def show(self) -> None:
			super().show() 
			print(f"Trunk diameter: {self._trunk_diameter}cm")
            

class Vegetable(Plant):
    def __init__(self, espece: str, height: float, time: int) -> None:
			super().__init__(espece, height, time)
			self._color = color

    def harvest_season()->None:
          
