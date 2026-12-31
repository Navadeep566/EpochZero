
# PART C: FUNCTION BEHAVIOUR

# 1. LOCAL AND GLOBAL SCOPE

# Example 1: Local Scope

def local_scope():

    name = "Rahul"

    print("Local Variable:", name)


local_scope()


# Example 2: Global Scope

name = "Priya"


def global_scope():

    print("Inside Function:", name)


global_scope()

print("Outside Function:", name)


# Example 3: Local and Global Variables with Same Name

name = "Arjun"


def same_variable():

    name = "Sneha"

    print("Inside Function:", name)


same_variable()

print("Outside Function:", name)


# Example 4: Modifying Global Variables

count = 10


def modify_global():

    global count

    count = count + 5

    print("Modified Count:", count)


modify_global()


# Example 5: Nonlocal Keyword

def outer_scope():

    number = 100

    def inner_scope():

        nonlocal number

        number = number + 50

    inner_scope()

    print("Nonlocal Variable:", number)


outer_scope()


# 2. NESTED FUNCTIONS

# Example 1: Basic Nested Function

def outer():

    print("Outer Function")

    def inner():

        print("Inner Function")

    inner()


outer()


# Example 2: Nested Function with Parameters

def calculator(a, b):

    def add():

        return a + b

    result = add()

    print("Addition:", result)


calculator(10, 20)


# Example 3: Accessing Outer Function Variables

def student_details():

    name = "Rahul"
    department = "CSE"

    def display():

        print("Name:", name)
        print("Department:", department)

    display()


student_details()


# Example 4: Returning an Inner Function

def greeting():

    def message():

        print("Welcome to Python!")

    return message


result = greeting()

result()


# Example 5: Closure

def multiplier(n):

    def multiply(x):

        return x * n

    return multiply


double = multiplier(2)
triple = multiplier(3)

print("Double:", double(10))
print("Triple:", triple(10))


# 3. LAMBDA FUNCTIONS

# Example 1: Basic Lambda Function

add = lambda a, b: a + b

print("Addition:", add(10, 20))


# Example 2: Square of a Number

square = lambda x: x * x

print("Square:", square(5))


# Example 3: Cube of a Number

cube = lambda x: x ** 3

print("Cube:", cube(3))


# Example 4: Even or Odd

check = lambda x: "Even" if x % 2 == 0 else "Odd"

print("Number Check:", check(7))


# Example 5: Maximum of Two Numbers

maximum = lambda a, b: a if a > b else b

print("Maximum:", maximum(10, 20))


# Example 6: Lambda with map()

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x * x, numbers))

print("Squares:", squares)


# Example 7: Lambda with filter()

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Even Numbers:", even_numbers)


# Example 8: Lambda with sorted()

students = [
    ("Rahul", 85),
    ("Priya", 92),
    ("Arjun", 78),
    ("Sneha", 95)
]

sorted_students = sorted(
    students,
    key=lambda x: x[1],
    reverse=True
)

print("Rankings:", sorted_students)


# 4. HIGHER-ORDER FUNCTIONS

# Example 1: Passing a Function as an Argument

def greet():

    return "Hello, Welcome to Python!"


def display(func):

    message = func()

    print(message)


display(greet)


# Example 2: Passing Different Functions as Arguments

def addition(a, b):

    return a + b


def multiplication(a, b):

    return a * b


def calculate(func, a, b):

    result = func(a, b)

    print("Result:", result)


calculate(addition, 10, 20)

calculate(multiplication, 10, 20)


# Example 3: Returning a Function

def operation(operator):

    def add(a, b):

        return a + b

    def multiply(a, b):

        return a * b

    if operator == "add":

        return add

    elif operator == "multiply":

        return multiply


addition_function = operation("add")

multiplication_function = operation("multiply")

print("Addition:", addition_function(10, 20))

print("Multiplication:", multiplication_function(10, 20))


# Example 4: Higher-Order Function with Lambda

def process(func, numbers):

    result = []

    for num in numbers:

        result.append(func(num))

    return result


numbers = [1, 2, 3, 4, 5]

squares = process(lambda x: x * x, numbers)

print("Processed Numbers:", squares)


# Example 5: Applying Different Operations

def apply_operation(func, numbers):

    return func(numbers)


def find_sum(numbers):

    return sum(numbers)


def find_max(numbers):

    return max(numbers)


numbers = [10, 20, 30, 40, 50]

print("Sum:", apply_operation(find_sum, numbers))

print("Maximum:", apply_operation(find_max, numbers))