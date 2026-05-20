# Get the number from the user
n = int(input('Enter the number: '))

# Check the number
if n > 0:
    print(f'{n} is positive')
elif n < 0:
    print(f'{n} is negative')
else:
    print(f'{n}  is zero')