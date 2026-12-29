
# ============================================================
#                    PYTHON TUPLES
# ============================================================

# A tuple is an ordered and immutable collection in Python.
# Tuples allow duplicate elements and different data types.
# Once created, tuple elements cannot be modified.


# ------------------------------------------------------------
# 1. CREATING A TUPLE
# ------------------------------------------------------------

# Creating a tuple using parentheses
fruits = ("apple", "banana", "orange", "mango")

print("Original Tuple:", fruits)

# Tuple with different data types
details = ("Navadeep", 21, 8.5, True)

print("Mixed Data Type Tuple:", details)

# Creating a tuple without parentheses (packing)
numbers = 10, 20, 30, 40

print("Tuple without Parentheses:", numbers)

# Creating a tuple with a single element
single_element = (10,)

print("Single Element Tuple:", single_element)

# Note: A comma is necessary when creating a single-element tuple.


# ------------------------------------------------------------
# 2. ACCESSING TUPLE ELEMENTS (INDEXING)
# ------------------------------------------------------------

colors = ("red", "green", "blue", "yellow", "black")

# Accessing elements using positive indexing
print("First Element:", colors[0])
print("Second Element:", colors[1])
print("Third Element:", colors[2])

# Accessing the last element
print("Last Element:", colors[4])


# ------------------------------------------------------------
# 3. NEGATIVE INDEXING
# ------------------------------------------------------------

# Negative indexing starts from the end of the tuple.

print("Last Element:", colors[-1])
print("Second Last Element:", colors[-2])
print("Third Last Element:", colors[-3])


# ------------------------------------------------------------
# 4. TUPLE SLICING
# ------------------------------------------------------------

numbers = (10, 20, 30, 40, 50, 60, 70)

# Extracting elements using slicing
print("Elements from index 1 to 4:", numbers[1:5])

# Extracting elements from the beginning
print("First Three Elements:", numbers[:3])

# Extracting elements until the end
print("Elements from index 3:", numbers[3:])

# Accessing the entire tuple
print("Complete Tuple:", numbers[:])

# Using step value
print("Every Second Element:", numbers[::2])

# Reversing a tuple using slicing
print("Reversed Tuple:", numbers[::-1])


# ------------------------------------------------------------
# 5. TUPLE IMMUTABILITY
# ------------------------------------------------------------

# Tuples are immutable, meaning their elements cannot be changed
# after creation.

fruits = ("apple", "banana", "orange")

print("Original Tuple:", fruits)

# The following operation will produce a TypeError.
# fruits[0] = "grapes"

# To modify a tuple, convert it into a list first.
fruit_list = list(fruits)

fruit_list[0] = "grapes"

# Convert the list back into a tuple.
fruits = tuple(fruit_list)

print("Modified Tuple:", fruits)


# ------------------------------------------------------------
# 6. TUPLE METHODS (count() AND index())
# ------------------------------------------------------------

numbers = (10, 20, 30, 20, 40, 20, 50)

# count() returns the number of occurrences of an element.
print("Count of 20:", numbers.count(20))

# index() returns the first occurrence of an element.
print("Index of 30:", numbers.index(30))

# index() can also accept start and end positions.
print("Index of 20 after position 2:", numbers.index(20, 2))


# ------------------------------------------------------------
# 7. TUPLE OPERATIONS (CONCATENATION AND REPETITION)
# ------------------------------------------------------------

tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)

# Concatenation: Combining two tuples using +
combined = tuple1 + tuple2

print("Concatenated Tuple:", combined)

# Repetition: Repeating tuple elements using *
repeated = tuple1 * 3

print("Repeated Tuple:", repeated)

# Checking whether an element exists using 'in'
print("Is 20 present?", 20 in tuple1)

# Checking whether an element does not exist using 'not in'
print("Is 100 absent?", 100 not in tuple1)


# ------------------------------------------------------------
# 8. TUPLE PACKING AND UNPACKING
# ------------------------------------------------------------

# Packing: Assigning multiple values to a single tuple.

student = ("Rahul", 21, "CSE")

print("Packed Tuple:", student)

# Unpacking: Assigning tuple elements to separate variables.

name, age, branch = student

print("Name:", name)
print("Age:", age)
print("Branch:", branch)

# Using * to collect remaining elements.

numbers = (10, 20, 30, 40, 50)

first, *remaining = numbers

print("First Element:", first)
print("Remaining Elements:", remaining)


# ------------------------------------------------------------
# 9. NESTED TUPLES
# ------------------------------------------------------------

# A tuple containing other tuples is called a nested tuple.

students = (
    ("Rahul", 21, "CSE"),
    ("Priya", 20, "ECE"),
    ("Arjun", 22, "IT")
)

print("Nested Tuple:", students)

# Accessing elements inside nested tuples.
print("First Student:", students[0])

print("First Student Name:", students[0][0])

print("Second Student Branch:", students[1][2])


# ------------------------------------------------------------
# 10. CONVERTING LIST TO TUPLE AND TUPLE TO LIST
# ------------------------------------------------------------

# Converting a list into a tuple.

fruits_list = ["apple", "banana", "orange"]

fruits_tuple = tuple(fruits_list)

print("List Converted to Tuple:", fruits_tuple)

# Converting a tuple into a list.

numbers_tuple = (10, 20, 30, 40)

numbers_list = list(numbers_tuple)

print("Tuple Converted to List:", numbers_list)


# ------------------------------------------------------------
# 11. ITERATING THROUGH A TUPLE
# ------------------------------------------------------------

languages = ("Python", "Java", "C++", "JavaScript")

# Using a for loop
for language in languages:
    print(language)

# Using range() and indexing
for i in range(len(languages)):
    print("Index:", i, "Value:", languages[i])


# ------------------------------------------------------------
# 12. BUILT-IN FUNCTIONS WITH TUPLES
# ------------------------------------------------------------

numbers = (10, 20, 30, 40, 50)

# Finding the length of a tuple
print("Length:", len(numbers))

# Finding the maximum element
print("Maximum:", max(numbers))

# Finding the minimum element
print("Minimum:", min(numbers))

# Finding the sum of all elements
print("Sum:", sum(numbers))

# Sorting a tuple (returns a list)
print("Sorted Tuple:", sorted(numbers))


# ============================================================
#                    END OF PYTHON TUPLES
# ============================================================
