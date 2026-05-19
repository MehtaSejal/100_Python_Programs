# Define all the functions for all the operations

def add(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

def floorDivision(a, b):
    return a // b

def modulus(a, b):
    return a % b


# Get the input
x = int(input('Enter the value for x = '))
y = int(input('Enter the value for y = '))

# Use the Functions
print('Sum            = ', add(x , y))
print('Subtraction    = ', subtraction(x , y))
print('Multiplication = ', multiplication(x ,y))
print('Division       = ', division(x , y))
print('Floor Division = ', floorDivision(x , y))
print('Modulus        = ', modulus(x , y))