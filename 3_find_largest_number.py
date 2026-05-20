# Find larget number

# Get the 3 numbers from the user
a = int(input('Enter 1st number:'))
b = int(input('Enter 2nd number:'))
c = int(input('Enter 3rd number:'))

# Compare these numbers
if a >= b and a >= c:
    largest = a
elif b >=c:
    largest = b
else:
    largest = c


# Using f-string will print the answer
print(f'Largest of {a}, {b}, {c} is {largest}')