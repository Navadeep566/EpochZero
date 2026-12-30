# PART A: PYTHON FUNCTIONS - FUNDAMENTALS

# 1. FUNCTION DEFINITION AND CALLING

def greet():
    print("Hello! Welcome to Python.")

# Function Calling
greet()
greet()


print("\n")


# 2. PARAMETERS AND ARGUMENTS

def introduce(name, age):
    print("Name:", name)
    print("Age:", age)

# Arguments
introduce("Rahul", 20)
introduce("Priya", 21)


print("\n")


# 3. RETURN STATEMENTS

def add(a, b):
    result = a + b
    return result

answer = add(10, 20)

print("Addition:", answer)


def multiply(a, b):
    return a * b

result = multiply(5, 4)

print("Multiplication:", result)


print("\n")


# 4. DEFAULT ARGUMENTS

def welcome(name, message="Welcome to Python!"):
    print("Hello", name)
    print(message)

# Using default value
welcome("Rahul")

# Providing a different value
welcome("Priya", "Happy Learning!")


print("\n")


# 5. POSITIONAL ARGUMENTS

def student(name, age, department):
    print("Name:", name)
    print("Age:", age)
    print("Department:", department)

# Arguments passed according to position
student("Arjun", 20, "CSE")


print("\n")


# 6. KEYWORD ARGUMENTS

def employee(name, age, salary):
    print("Name:", name)
    print("Age:", age)
    print("Salary:", salary)

# Arguments passed using parameter names
employee(
    salary=30000,
    name="Rahul",
    age=22
)


print("\n")


# 7. COMBINING POSITIONAL AND KEYWORD ARGUMENTS

def course(name, duration, price):
    print("Course:", name)
    print("Duration:", duration)
    print("Price:", price)

course("Python", duration="3 Months", price=5000)
