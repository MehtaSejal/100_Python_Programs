class NumberList:
    def __init__(self, numbers):
        self.numbers = numbers

    def find_largest(self):
        largest = self.numbers[0]
        for num in self.numbers:
            if num > largest:
                largest = num
        return largest
        

# Get input from the user
count = int(input('How many numbers u want to enter: '))

numbers = []
for i in range(count):
    val = int(input(f'Enter number {i + 1}: '))
    numbers.append(val)


# Create the object and find the largest 
nlist = NumberList(numbers)
largest = nlist.find_largest()

# Show the result
print(f'You entered: {numbers}')
print(f'The largest number is {largest}')