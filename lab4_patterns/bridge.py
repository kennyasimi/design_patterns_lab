from abc import ABC, abstractmethod

class Renderer(ABC):
    @abstractmethod
    def draw_circle(self, radius):
        pass

class VectorRenderer(Renderer):
    def draw_circle(self, radius):
        return f"Drawing circle vector with radius {radius}"

class RasterRenderer(Renderer):
    def draw_circle(self, radius):
        return f"Drawing circle raster with radius {radius}"

class Shape:
    def __init__(self, renderer: Renderer):
        self.renderer = renderer

class Circle(Shape):
    def __init__(self, renderer: Renderer, radius):
        super().__init__(renderer)
        self.radius = radius

    def draw(self):
        return self.renderer.draw_circle(self.radius)

v = VectorRenderer()
r = RasterRenderer()
circle1 = Circle(v, 5)
circle2 = Circle(r, 10)
print(circle1.draw())
print(circle2.draw())
