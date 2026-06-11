"""
HeFDI Code School Day 1 - Introduction to OOP
"""

from turtle import circle

from numpy import square


class Circle:

    def __init__(self, center_x: float, center_y: float, radius: float) -> None:
        self._center_x = center_x
        self._center_y = center_y
        self.radius = radius

    def scale(self, factor: float) -> None:
         if factor <= 0:
              return
         self._radius *= factor

    def translate(self, dx: float, dy: float) -> None:
        self._center_x += dx
        self._center_y += dy

    def draw(self) -> None:
        print(
             f"Circle with {self._center_x=}, {self._center_y=} and {self.radius=}. It is {color}!"
        )
# ----------
# App

def app() -> None:
        circle = Circle(10, 20, 50)
        circle.draw("pink")
        circle.translate(40, 50)
        circle.draw("red")
        circle.scale(-2)
        circle.draw("red")

        square = Square(10, )
        


app()