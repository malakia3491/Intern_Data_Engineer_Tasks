import unittest
import warnings
import math

from geometry_lib.shapes.circle import Circle

class TestCircle(unittest.TestCase):
   
    def test_create_circle(self):
        circle = Circle(radius=1)
        self.assertEqual(circle.radius, 1)
        
    def test_create_circle_with_negative_radius(self):
        with self.assertRaises(ValueError):
            Circle(radius=-1)
        
    def test_create_circle_with_invalid_radius_type(self):    
        with self.assertRaises(ValueError):
            Circle(radius='ABC') 
    
    def test_create_circle_with_big_radius(self):          
        with self.assertRaises(ValueError):
            Circle(radius=10**1000)     
    
    def test_create_circle_with_small_radius(self):          
        with self.assertRaises(ValueError):
            Circle(radius=1e-400)  
    
    def test_denormalized_precision_warning(self):
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            circle = Circle(radius=1e-16)
            self.assertTrue(any("precision" in str(warning.message) for warning in w))
        
    def test_get_area(self):        
        circle = Circle(radius=1)        
        self.assertEqual(circle.area, math.pi)
    
    def test_get_area_with_float_radius(self):
        circle = Circle(radius=1.1)        
        self.assertAlmostEqual(first=circle.area, second=math.pi * 1.21, delta=1e-7)
                        
if __name__ == "__main__":
    unittest.main()