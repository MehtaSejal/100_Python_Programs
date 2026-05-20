# Using class 


#Defining the class
class Number:
    def __init__(self, value):
        self.value = value

    def is_even(self):
        return self.value % 2 == 0
    
    def is_odd(self):
        return not self.is_even()
    
    def describe(self):
        kind = 'even' if self.is_even() else 'odd'
        return f'{self.value} is {kind}' 


# Get the input from the user
# u_input = int(input('Enter the number: '))

# One liner
n = Number(int(input('Enter the number: ')))

# pass that input to the class
# n = Number(u_input)

# use the methods 
print(n.describe())


