# =============================================================================
# Question 3: Using super() in Rectangle class with Shape base class
# =============================================================================

class Shape:
    """Base Shape class"""
    
    def __init__(self, name, color="Unknown"):
        self.name = name
        self.color = color
        print(f"Shape initialized: {name} with color {color}")
    
    def calculate_area(self):
        """Base method - does nothing by default"""
        print("Base Shape calculate_area() called")
        return 0


class Rectangle3(Shape):
    """Rectangle class demonstrating super() usage"""
    
    def __init__(self, width, height, color="White"):
        # Call parent constructor using super()
        super().__init__("Rectangle", color)
        self.width = width
        self.height = height
    
    def calculate_area(self):
        """Calculate rectangle area while calling parent method"""
        # Call the parent's calculate_area method using super()
        super().calculate_area()
        
        # Now calculate the actual area
        area = self.width * self.height
        print(f"Rectangle area calculated: {area}")
        return area
