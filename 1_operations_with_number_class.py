# Class

# creating class for operations

class Calculation:

# Default Constructor: runs when we create a new class
    def __init__(self, a, b):
        self.a = a
        self.b = b

    # Each operation is a method
    def add(self):
     return self.a + self.b
    
    def subtraction(self):
       return self.a - self.b
    
    def multiplication(self):
       return self.a * self.b
    
    def division(self):
       return self.a / self.b
    
# Get the input
x = int(input('Enter the value for x ='))
y = int(input('Enter the value for y ='))

# Create Claculation object that holds those 2 values
cal = Calculation(x, y)

# Use object's methods
print('Sum            = ', cal.add())
print('Subtraction    = ', cal.subtraction())
print('Multiplication = ', cal.multiplication())
print('Division       = ', cal.division())
