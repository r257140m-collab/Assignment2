# =============================================================================
# Question 1: Vehicle Class Hierarchy with Method Overriding
# =============================================================================

class Vehicle:
    """Base Vehicle class"""
    
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def start_engine(self):
        """Base method to be overridden in subclasses"""
        return f"The {self.brand} {self.model} engine is starting..."
    
    def get_info(self):
        """Common method for all vehicles"""
        return f"{self.year} {self.brand} {self.model}"


class Car(Vehicle):
    """Car subclass inheriting from Vehicle"""
    
    def __init__(self, brand, model, year, doors):
        super().__init__(brand, model, year)
        self.doors = doors
    
    def start_engine(self):
        """Override the start_engine method for cars"""
        return f"The {self.brand} {self.model} car engine roars to life with a smooth purr!"
    
    def open_trunk(self):
        """Car-specific method"""
        return f"Opening the trunk of the {self.brand} {self.model}"


class Bike(Vehicle):
    """Bike subclass inheriting from Vehicle"""
    
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type  # mountain, road, hybrid, etc.
    
    def start_engine(self):
        """Override the start_engine method for bikes"""
        return f"The {self.brand} {self.model} motorcycle engine revs with a loud roar!"
    
    def wheelie(self):
        """Bike-specific method"""
        return f"Performing a wheelie on the {self.brand} {self.model}!"