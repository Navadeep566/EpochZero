# PART B: PYTHON FUNCTIONS - ADVANCED ARGUMENTS

# 1. *args

def add_numbers(*numbers):

    total = 0

    for num in numbers:
        total += num

    return total

print("Using *args:")

print(add_numbers(10, 20))
print(add_numbers(10, 20, 30))
print(add_numbers(10, 20, 30, 40))


print("\n")


# 2. **kwargs

def display_details(**details):

    for key, value in details.items():
        print(key, ":", value)

print("Using **kwargs:")

display_details(
    name="Rahul",
    age=20,
    department="CSE"
)

print()

display_details(
    name="Priya",
    age=21,
    department="ECE",
    city="Hyderabad",
    cgpa=8.5
)


print("\n")


# 3. KEYWORD-ONLY ARGUMENTS

def calculate_price(product, *, quantity, price):

    total = quantity * price

    print("Product:", product)
    print("Quantity:", quantity)
    print("Price:", price)
    print("Total:", total)

print("Keyword-only arguments:")

calculate_price(
    "Laptop",
    quantity=2,
    price=50000
)

# Incorrect usage:
# calculate_price("Laptop", 2, 50000)


print("\n")


# 4. POSITIONAL-ONLY ARGUMENTS

def divide(a, b, /):

    return a / b

print("Positional-only arguments:")

print(divide(20, 5))
print(divide(100, 10))