import math

from .shape import Shape

class Circle(Shape):
    def __init__(self, radius: float=0):            
        self._is_valid_params(radius)
        if radius <= 0:
            raise ValueError("Radius must be positive number")        
        self._radius = radius
        
    @property
    def radius(self) -> float:
        return self._radius
    
    @property
    def area(self) -> float:
        return math.pi * math.pow(self._radius, 2) 