"""Design a Shape base class with area() and perimeter() methods.
 Implement derived classes Circle, Rectangle, and Triangle.
"""

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        self.pi = 3.14

    def area(self):
        print(f"Circle Area: {self.pi * self.radius * self.radius}")

    def perimeter(self):
        print(f"Circle Perimeter: {2 * self.pi * self.radius}")

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        print(f"Rectangle Area: {self.length * self.width}")

    def perimeter(self):
        print(f"Rectangle Perimeter: {2 * (self.length + self.width)}")

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        area = (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
        print(f"Triangle Area: {area}")

    def perimeter(self):
        print(f"Triangle Perimeter: {self.a + self.b + self.c}")

shapes = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 4, 5)
]

for shape in shapes:
    shape.area()
    shape.perimeter()
    print("------")
