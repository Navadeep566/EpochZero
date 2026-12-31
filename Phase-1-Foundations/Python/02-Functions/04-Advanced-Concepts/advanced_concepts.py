# PART D: ADVANCED PYTHON CONCEPTS
# Project: Student Performance Management

# 1. RECURSION

# Calculate factorial using recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print("1. RECURSION")
print("Factorial:", factorial(5))


# 2. DECORATORS

# A decorator adds extra functionality
# to an existing function.

def student_decorator(func):

    def wrapper():
        print("\nGenerating student report...")

        func()

        print("Report generated successfully!")

    return wrapper


@student_decorator
def student_report():
    print("Student Name: Rahul")
    print("CGPA: 8.5")


print("\n2. DECORATORS")
student_report()


# 3. GENERATORS

# Generate student names one by one
# using yield.

def student_generator():

    students = ["Rahul", "Priya", "Arjun", "Sneha"]

    for student in students:
        yield student


print("\n3. GENERATORS")

students = student_generator()

for student in students:
    print(student)


# 4. ITERATORS

# Manually access elements using next().

print("\n4. ITERATORS")

student_names = ["Rahul", "Priya", "Arjun"]

student_iterator = iter(student_names)

print(next(student_iterator))
print(next(student_iterator))
print(next(student_iterator))
