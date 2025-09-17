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
    print("Processing sound...")
    sound = sound_object.make_sound()
    print(f"Sound produced: {sound}")
    return sound
