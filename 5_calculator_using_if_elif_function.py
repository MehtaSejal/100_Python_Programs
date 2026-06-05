# Calculator using Function

a = int(input('Enter 1st Number: '))
b = int(input('Enter 2nd Number: '))
op = input('Enter Operator: ')

def calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            return 'Error: Devide By Zero'
        else:
            return a / b
    else:
        return 'Error: Invalid Operator..'
    

result = calculator(a, b, op)
print(f'{a} {op} {b} = {result}')