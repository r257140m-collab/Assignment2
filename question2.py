# =============================================================================
# Question 2: Polymorphism with Shapes - Total Area Calculation
# =============================================================================

import math


class Circle:
    """Circle shape class"""
    
    def __init__(self, radius):
        self.radius = radius
    
    def calculate_area(self):
        """Calculate area of circle"""
        return math.pi * self.radius ** 2
    
    def __str__(self):
        return f"Circle(radius={self.radius})"


class Rectangle:
    """Rectangle shape class"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def calculate_area(self):
        """Calculate area of rectangle"""
        return self.width * self.height
    
    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class Triangle:
    """Triangle shape class"""
    
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def calculate_area(self):
        """Calculate area of triangle"""
        return 0.5 * self.base * self.height
    
    def __str__(self):
        return f"Triangle(base={self.base}, height={self.height})"


def calculate_total_area(shapes):
    """
    Function that takes a list of different shapes and calculates 
    the total area using polymorphism
    """
    total_area = 0
    
    print("Calculating areas:")
    for shape in shapes:
        area = shape.calculate_area()
        print(f"  {shape}: {area:.2f}")
        total_area += area
    
    return total_area
