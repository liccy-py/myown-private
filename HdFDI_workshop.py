"""
HeFDI Code School Day 1 - Introduction to OOP
"""

from turtle import circle


class Circle:

    def __init__(self, center_x: float, center_y: float, radius: float) -> None:
        self._center_x = center_x
        self._center_y = center_y
        self.radius = radius


    def translate(self, dx: float, dy: float) -> None:
        self._center_x += dx
        self._center_y += dy

    def draw(self) -> None:
        print(f"Circle with {self._center_x=}, {self._center_y=} and {self.radius=}")
# ----------
# App

def app() -> None:
        circle = Circle(10, 20, 50)
        circle.draw()
        circle.translate(40, 50)
        circle.draw()
        


app()