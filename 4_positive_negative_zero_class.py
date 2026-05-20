# defining the class

class Number:
    def __init__(self, value):
        self.value = value

    def check(self):
        if self.value > 0:
            return 'Positive'
        elif self.value < 0:
            return 'Negative'
        else:
            return 'Zero'
        
# Get the input from the user
num = int(input('Enter the value: '))

# Create the object and ask it
result = Number(num).check()

# Show the result
print(f'{num} is {result}')