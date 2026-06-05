# Clalculator Using if elif

# User input
a = float(input('Enter the First number: '))
b = float(input('Enter the Second number: '))
op = input('Enter the operator: ')

# Conditions
if op == '+':
    result = a + b
elif op == '-':
    result = a - b
elif op == '*':
    result = a * b
elif op == '/':
    if b == 0:
        result = 'Error: Can not Divide By Zero'
    else:
        result = a / b
else:
    result = 'Error: Invalid Oprator'

print(f'Result of {a} {op} {b} = {result}')