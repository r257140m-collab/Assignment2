from abc import ABC, abstractmethod
import math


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


# =============================================================================
# Question 2: Polymorphism with Shapes - Total Area Calculation
# =============================================================================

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


# =============================================================================
# Question 4: Polymorphism with process_sound function
# =============================================================================

class Dog:
    """Dog class with make_sound method"""
    
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    
    def make_sound(self):
        """Dog's implementation of make_sound"""
        return f"{self.name} the {self.breed} says: Woof! Woof!"


class Cat:
    """Cat class with make_sound method"""
    
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    
    def make_sound(self):
        """Cat's implementation of make_sound"""
        return f"{self.name} the {self.breed} says: Meow! Purr..."


class Duck:
    """Duck class with make_sound method"""
    
    def __init__(self, name):
        self.name = name
    
    def make_sound(self):
        """Duck's implementation of make_sound"""
        return f"{self.name} the duck says: Quack! Quack!"


def process_sound(sound_object):
    """
    Function that works with any object that has a make_sound() method.
    Demonstrates polymorphism - works with Dog, Cat, Duck, etc.
    """
    print("Processing sound...")
    sound = sound_object.make_sound()
    print(f"Sound produced: {sound}")
    return sound


# =============================================================================
# Question 5: Abstract Base Classes (ABC) with FileHandler
# =============================================================================

class FileHandler(ABC):
    """Abstract base class for file handlers"""
    
    def __init__(self, filename):
        self.filename = filename
    
    @abstractmethod
    def read(self):
        """Abstract method - must be implemented by subclasses"""
        pass
    
    @abstractmethod
    def write(self, data):
        """Abstract method - must be implemented by subclasses"""
        pass
    
    def get_file_info(self):
        """Concrete method available to all subclasses"""
        return f"File: {self.filename}"


class TextFileHandler(FileHandler):
    """Concrete implementation for handling text files"""
    
    def __init__(self, filename):
        super().__init__(filename)
        self.encoding = 'utf-8'
    
    def read(self):
        """Implementation of abstract read method for text files"""
        try:
            with open(self.filename, 'r', encoding=self.encoding) as file:
                content = file.read()
                print(f"Read text from {self.filename}: {len(content)} characters")
                return content
        except FileNotFoundError:
            print(f"Text file {self.filename} not found. Returning sample content.")
            return "Sample text content"
    
    def write(self, data):
        """Implementation of abstract write method for text files"""
        try:
            with open(self.filename, 'w', encoding=self.encoding) as file:
                file.write(str(data))
                print(f"Written text data to {self.filename}")
        except Exception as e:
            print(f"Error writing to text file: {e}")


class BinaryFileHandler(FileHandler):
    """Concrete implementation for handling binary files"""
    
    def read(self):
        """Implementation of abstract read method for binary files"""
        try:
            with open(self.filename, 'rb') as file:
                content = file.read()
                print(f"Read binary data from {self.filename}: {len(content)} bytes")
                return content
        except FileNotFoundError:
            print(f"Binary file {self.filename} not found. Returning sample content.")
            return b"Sample binary content"
    
    def write(self, data):
        """Implementation of abstract write method for binary files"""
        try:
            # Ensure data is bytes
            if isinstance(data, str):
                data = data.encode('utf-8')
            
            with open(self.filename, 'wb') as file:
                file.write(data)
                print(f"Written binary data to {self.filename}")
        except Exception as e:
            print(f"Error writing to binary file: {e}")



def main():
    
    print("=" * 60)
    print("QUESTION 1: Vehicle Class Hierarchy")
    print("=" * 60)
    
    # Create vehicle objects
    car = Car("Toyota", "Camry", 2023, 4)
    bike = Bike("Honda", "CBR600RR", 2023, "Sport")
    
    print(f"Car: {car.get_info()}")
    print(car.start_engine())
    print(car.open_trunk())
    print()
    
    print(f"Bike: {bike.get_info()}")
    print(bike.start_engine())
    print(bike.wheelie())
    print()
    
    print("=" * 60)
    print("QUESTION 2: Polymorphism - Total Area Calculation")
    print("=" * 60)
    
    # Create different shapes
    shapes = [
        Circle(5),
        Rectangle(4, 6),
        Triangle(8, 3),
        Circle(3),
        Rectangle(2, 10)
    ]
    
    total_area = calculate_total_area(shapes)
    print(f"\nTotal area of all shapes: {total_area:.2f}")
    print()
    
    print("=" * 60)
    print("QUESTION 3: Using super() with Shape and Rectangle")
    print("=" * 60)
    
    # Demonstrate super() usage
    rect = Rectangle3(5, 4, "Blue")
    area = rect.calculate_area()
    print(f"Final area: {area}")
    print()
    
    print("=" * 60)
    print("QUESTION 4: Polymorphism with process_sound")
    print("=" * 60)
    
    # Create different animals
    dog = Dog("Buddy", "Golden Retriever")
    cat = Cat("Whiskers", "Persian")
    duck = Duck("Donald")
    
    # Demonstrate polymorphism
    animals = [dog, cat, duck]
    
    for animal in animals:
        process_sound(animal)
        print()
    
    print("=" * 60)
    print("QUESTION 5: Abstract Base Classes (ABC)")
    print("=" * 60)
    
    # Create file handlers
    text_handler = TextFileHandler("sample.txt")
    binary_handler = BinaryFileHandler("sample.bin")
    
    print("Text File Handler:")
    print(text_handler.get_file_info())
    text_handler.write("Hello, this is sample text content!")
    content = text_handler.read()
    print(f"Content preview: {content[:50]}...")
    print()
    
    print("Binary File Handler:")
    print(binary_handler.get_file_info())
    binary_handler.write("Hello, this is binary content!")
    binary_content = binary_handler.read()
    print(f"Binary content preview: {binary_content[:30]}...")
    print()
    

if __name__ == "__main__":
    main()