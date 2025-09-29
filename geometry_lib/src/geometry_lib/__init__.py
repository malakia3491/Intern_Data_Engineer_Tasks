"""
Geometry Library - a library for calculating areas of geometric shapes.
"""

from .shapes.shape import Shape
from .shapes.circle import Circle
from .shapes.triangle import Triangle

__version__ = "0.1.0"
__all__ = ["Circle", "Triangle", "Shape"]