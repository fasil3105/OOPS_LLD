from abc import abstractmethod, ABC
import math

class Shape(ABC):

    def __init__(self, name : str):
        self._shape_name = name

    
    def area(self):
        return 0 

    
    def perimeter(self):
        return 0

    def describe(self):
        print(f'Shape : {self._shape_name}, Area : {self.area():.2f}, Perimeter: {self.perimeter():.2f}')

class Circle(Shape):

    def __init__(self, radius : float):
        super().__init__("Circle")
        self._radius = radius

    def area(self) -> float:

        return   math.pi * self._radius**2

    def perimeter(self) -> float:

        return 2 * math.pi * self._radius

class Rectangle(Shape):

    def __init__(self, width : float, height : float):
        super().__init__("Rectangle")
        self._width = width
        self._height = height

    def area(self)-> float:

        return self._width * self._height

    def perimeter(self) -> float:

        return 2 * (self._width + self._height)

if __name__ == "__main__":

    circle1 = Circle(19)
    circle1.describe()

    rect1 = Rectangle(19,50)
    rect1.describe()

        
        