# Find odd or even using function

# Define the function
def is_even(n):
    return n % 2 == 0

# we can use as many times as we want
print(is_even(2))
print(is_even(7))
print(is_even(32))
print(is_even(83))

# Get input from the user
num = int(input('Enter the number: '))

if is_even(num):
    print(num, 'is Even')

else:
    print(num, 'is odd')