# Calculator using if elif

a = float(input('Enter 1St Number: '))
b = float(input('Enter 2nd Number: '))
op = input('Enter the Operator: ')

class Calculator:
    def calculator(self, a, b, op):
        if op == '+':
            return a + b
        elif op == '-':
            return a - b
        elif op == '*':
            return a * b
        elif op == '/':
            if b == 0:
                return 'Error: Cannot Divide by Zero'
            else:
                return a / b
        else:
            return 'Invalid Operator'
         

calc = Calculator()
result = calc.calculator(a, b, op)

print(f'{a} {op} {b}: {result}')