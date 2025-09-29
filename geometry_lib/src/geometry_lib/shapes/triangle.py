import math

from .shape import Shape

class Triangle(Shape):
    def __init__(
        self,
        a: float,
        b: float,
        c: float
    ):
        sides = [a, b, c]
        self._is_valid_params(*sides)        
        sides = sorted(sides)     
        if any(side <= 0 for side in sides):
           raise ValueError("The lengths of the sides of a triangle must be positive.")        
        if (a + b < c) or (a + c < b) or (c + b < a):
           raise ValueError("The sum of the lengths of any two sides of a triangle is always greater than the length of the third side.")      
               
        self._a = a
        self._b = b
        self._c = c
        self._sides = sides
        
    @property
    def sides(self) -> list[float]:       
        return self._sides
    
    @property
    def perimeter(self) -> float:
        return sum(self.sides)
    
    @property
    def area(self) -> float:
        p = self.perimeter / 2
        return math.sqrt(p*(p - self._a)*(p - self._b)*(p - self._c))
    
    @property
    def is_right_angled(self, tolerance: float=1e-7) -> bool:
        return abs(self._sides[0]**2 + self._sides[1]**2 - self._sides[2]**2) < tolerance