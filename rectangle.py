class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2*(self.length + self.width)

    def display_info(self):
        area = self.area()
        perimeter = self.perimeter()
        print(f"The length of a rectangle is {self.length}. The width is {self.width}")
        print(f"The area is {area}. The perimeter is {perimeter}")

rectangle = Rectangle(5, 3)
rectangle.display_info()