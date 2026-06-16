# Task 3 — Abstraction 🏧

# Create Abstract class Shape:
# - Abstract method → area()
# - Abstract method → perimeter()

# Create 2 child classes:
# - Square  → area()      → "Square area = side x side"
#            → perimeter() → "Square perimeter = 4 x side"

# - Circle  → area()      → "Circle area = pi x r x r"
#            → perimeter() → "Circle perimeter = 2 x pi x r"

# Create objects and call methods

from abc import ABC,abstractmethod

class Shape(ABC):
    def Area(self):
        pass
    def Perimeter(self):
        pass

class Square(Payment):
    def Area(self):
        print("Paid via Gpay")

class  Circle(Payment):
    def pay(self):
        print("Paid via Cash")