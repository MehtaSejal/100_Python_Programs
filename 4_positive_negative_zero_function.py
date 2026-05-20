# with function

def check_number(n):
    if n > 0:
        return 'Positive'
    elif n < 0:
        return 'Negative'
    else:
        return 'Zero'
    

# Get the input from the user 
num = int(input('Enter a number: '))

# Use the functions and print the result
result = check_number(num)
print(f'{num} is {result}')