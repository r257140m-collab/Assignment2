# =============================================================================
# Question 5: Abstract Base Classes (ABC) with FileHandler
# =============================================================================

from abc import ABC, abstractmethod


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
