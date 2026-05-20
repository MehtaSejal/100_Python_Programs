# Find Odd or Even number


# Normal way

# Get the number from the user
n = int(input('Enter the number: '))

    # Using modulo will check if its odd or even
if n % 2 == 0:
    print(n, 'is Even')

else:
    print(n, 'is Odd')


# One Liner version of abobe program
#n = int(input('Enter the number: '))
#print(n, 'is', 'Even' if n % 2 == 0 else 'odd')
