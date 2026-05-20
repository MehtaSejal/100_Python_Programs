# Find largest number using function

# Defining Function

def find_largest(numbers):
    largest = numbers[0]                # start with the first number
    for num in numbers:                 # look at every number
        if num > largest:               # found a bigger one?
            largest = num               # update our best
    return largest                      # give back the winner


# Ask the user how many numbers
count = int(input('How many numbers u want to enter: '))

# Build the list, one number at a time
numbers = []                            # empty box to start
for i in range(count):                  # loop 'count' times
    val = int(input(f'Enter number {i + 1}: '))   # ask for one number
    numbers.append(val)                 # drop it in the box

# Use the function and print the result
largest = find_largest(numbers)         # send the list, get the answer
print(f'You entered: {numbers}')        # show the list
print(f'The largest number is {largest}')  # show the answer