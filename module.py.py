import math

def addition(x, y):
return x + y

def subtraction(x, y):
return x - y

def multiplication(x, y):
return x * y

def division(x, y):
if y == 0:
return "Division Not Possible"
return round(x / y, 2)

def find_square(x):
return pow(x, 2)

def find_cube(x):
return pow(x, 3)

def find_sqrt(x):
if x < 0:
return "Square Root Not Defined"
return round(math.sqrt(x), 2)

def find_factorial(x):
if x < 0:
return "Factorial Not Possible"
return math.factorial(int(x))
