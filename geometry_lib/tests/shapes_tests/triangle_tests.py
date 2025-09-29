import unittest
import warnings
import math

from geometry_lib.shapes.triangle import Triangle

class TestTriangle(unittest.TestCase):
   
    def test_create_triangle(self):
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.sides, [3, 4, 5])
        
    def test_create_triangle_with_negative_side(self):
        with self.assertRaises(ValueError):
            Triangle(-1, 2, 3)
        
    def test_create_triangle_with_invalid_side_type(self):    
        with self.assertRaises(ValueError):
            Triangle('0', 2, 3)
    
    def test_create_triangle_with_zero_side(self):          
        with self.assertRaises(ValueError):
            Triangle(0, 4, 5)
    
    def test_create_triangle_with_invalid_inequality(self):          
        with self.assertRaises(ValueError):
            Triangle(1, 1, 3)
    
    def test_get_area(self):        
        triangle = Triangle(3, 4, 5)        
        self.assertEqual(triangle.area, 6.0)
    
    def test_get_area_equilateral(self):
        triangle = Triangle(2, 2, 2)
        expected_area = math.sqrt(3)
        self.assertAlmostEqual(triangle.area, expected_area, delta=1e-7)
    
    def test_get_perimeter(self):
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.perimeter, 12.0)
    
    def test_is_right_angled(self):
        triangle = Triangle(3, 4, 5)
        self.assertTrue(triangle.is_right_angled)
    
    def test_is_not_right_angled(self):
        triangle = Triangle(3, 4, 6)
        self.assertFalse(triangle.is_right_angled)
    
    def test_is_right_angled_with_tolerance(self):
        triangle = Triangle(3, 4, 5)
        self.assertTrue(triangle.is_right_angled)
    
    def test_is_right_angled_close_but_not(self):
        triangle = Triangle(3, 4, 5.1)
        self.assertFalse(triangle.is_right_angled)
    
    def test_area_with_floating_point(self):
        triangle = Triangle(3.5, 4.5, 5.5)
        p = (3.5 + 4.5 + 5.5) / 2
        expected = math.sqrt(p * (p - 3.5) * (p - 4.5) * (p - 5.5))
        self.assertAlmostEqual(triangle.area, expected, delta=1e-7)
    
    def test_sides_property(self):
        triangle = Triangle(5, 3, 4)  
        self.assertEqual(triangle.sides, [3, 4, 5])
    
    def test_very_small_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(1e-324, 2e-324, 2e-324)
    
    def test_very_large_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(1e100, 2e100, 2e100)
    
    def test_denormalized_precision_warning(self):
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            triangle = Triangle(1e-16, 2e-10, 2e-10)
            self.assertTrue(any("precision" in str(warning.message).lower() for warning in w))
                        
if __name__ == "__main__":
    unittest.main()