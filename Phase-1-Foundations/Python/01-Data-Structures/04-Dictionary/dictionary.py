
# A dictionary is a mutable collection that stores data
# in key-value pairs.
# Dictionaries preserve insertion order.
# Keys must be unique and immutable (hashable).
# Values can contain duplicate elements and different data types.


# ------------------------------------------------------------
# 1. CREATING A DICTIONARY
# ------------------------------------------------------------

# Creating a dictionary using curly braces
student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE",
    "cgpa": 8.5
}

print("Original Dictionary:", student)

# Creating an empty dictionary
empty_dict = {}

print("Empty Dictionary:", empty_dict)

# Creating a dictionary using dict()
employee = dict(name="Arjun", age=25, department="IT")

print("Dictionary using dict():", employee)

# Dictionary with different data types
details = {
    "name": "Priya",
    "age": 20,
    "marks": [85, 90, 95],
    "is_student": True
}

print("Mixed Data Type Dictionary:", details)


# ------------------------------------------------------------
# 2. ACCESSING DICTIONARY ELEMENTS
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}

# Accessing values using keys
print("Student Name:", student["name"])
print("Student Age:", student["age"])
print("Student Branch:", student["branch"])

# Accessing values using get()
print("Name using get():", student.get("name"))

# get() returns None if the key does not exist.
print("Marks:", student.get("marks"))

# get() can also return a default value.
print("Marks:", student.get("marks", 0))


# ------------------------------------------------------------
# 3. ADDING ELEMENTS TO A DICTIONARY
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21
}

# Adding a new key-value pair
student["branch"] = "CSE"

print("After Adding Branch:", student)

# Adding another key-value pair
student["cgpa"] = 8.5

print("After Adding CGPA:", student)

# Adding multiple key-value pairs using update()
student.update({
    "city": "Hyderabad",
    "year": 3
})

print("After update():", student)


# ------------------------------------------------------------
# 4. MODIFYING DICTIONARY ELEMENTS
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}

# Modifying an existing value using its key
student["age"] = 22

print("After Modifying Age:", student)

# Modifying multiple values using update()
student.update({
    "branch": "IT",
    "age": 23
})

print("After update():", student)


# ------------------------------------------------------------
# 5. REMOVING ELEMENTS FROM A DICTIONARY
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE",
    "cgpa": 8.5
}

# pop() removes the specified key and returns its value.
removed_value = student.pop("age")

print("Removed Value:", removed_value)
print("After pop():", student)

# popitem() removes and returns the last inserted key-value pair.
removed_item = student.popitem()

print("Removed Item:", removed_item)
print("After popitem():", student)

# del removes a specified key-value pair.
del student["branch"]

print("After del:", student)

# clear() removes all elements from the dictionary.
student.clear()

print("After clear():", student)


# ------------------------------------------------------------
# 6. ACCESSING DICTIONARY KEYS, VALUES AND ITEMS
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}

# keys() returns all dictionary keys.
print("Keys:", student.keys())

# values() returns all dictionary values.
print("Values:", student.values())

# items() returns key-value pairs.
print("Items:", student.items())


# ------------------------------------------------------------
# 7. ITERATING THROUGH A DICTIONARY
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}

# Iterating through keys
for key in student:
    print("Key:", key)

# Iterating through values
for value in student.values():
    print("Value:", value)

# Iterating through key-value pairs
for key, value in student.items():
    print(key, ":", value)


# ------------------------------------------------------------
# 8. CHECKING MEMBERSHIP IN A DICTIONARY
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}

# 'in' checks whether a key exists.
print("Is name present?", "name" in student)

# 'not in' checks whether a key does not exist.
print("Is marks absent?", "marks" not in student)

# Membership operators check keys by default, not values.
print("Is Rahul a key?", "Rahul" in student)


# ------------------------------------------------------------
# 9. DICTIONARY LENGTH
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE",
    "cgpa": 8.5
}

# len() returns the number of key-value pairs.
print("Dictionary Length:", len(student))


# ------------------------------------------------------------
# 10. NESTED DICTIONARIES
# ------------------------------------------------------------

# A dictionary containing other dictionaries is called
# a nested dictionary.

students = {
    "student1": {
        "name": "Rahul",
        "age": 21,
        "branch": "CSE"
    },
    "student2": {
        "name": "Priya",
        "age": 20,
        "branch": "ECE"
    }
}

print("Nested Dictionary:", students)

# Accessing nested dictionary elements
print("First Student:", students["student1"])

print("Student Name:", students["student1"]["name"])

print("Second Student Branch:", students["student2"]["branch"])


# ------------------------------------------------------------
# 11. DICTIONARY METHODS (copy() AND fromkeys())
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "age": 21
}

# copy() creates a shallow copy of the dictionary.
student_copy = student.copy()

print("Original Dictionary:", student)
print("Copied Dictionary:", student_copy)

# fromkeys() creates a dictionary using given keys
# and a common default value.
keys = ("name", "age", "branch")

new_student = dict.fromkeys(keys, "Not Assigned")

print("Dictionary using fromkeys():", new_student)


# ------------------------------------------------------------
# 12. DICTIONARY COMPREHENSION
# ------------------------------------------------------------

# Dictionary comprehension provides a shorter way
# to create dictionaries.

# Creating a dictionary of numbers and their squares.
squares = {x: x ** 2 for x in range(1, 6)}

print("Squares Dictionary:", squares)

# Creating a dictionary using a condition.
even_squares = {
    x: x ** 2 for x in range(1, 11) if x % 2 == 0
}

print("Even Squares Dictionary:", even_squares)


# ------------------------------------------------------------
# 13. MERGING DICTIONARIES
# ------------------------------------------------------------

dict1 = {
    "name": "Rahul",
    "age": 21
}

dict2 = {
    "branch": "CSE",
    "cgpa": 8.5
}

# Using update() to merge dictionaries.
merged = dict1.copy()
merged.update(dict2)

print("Merged Dictionary:", merged)

# Using | operator (Python 3.9+).
merged = dict1 | dict2

print("Merged using |:", merged)


# ------------------------------------------------------------
# 14. CONVERTING LISTS AND TUPLES INTO DICTIONARIES
# ------------------------------------------------------------

# Converting a list of key-value pairs into a dictionary.
pairs = [
    ("name", "Rahul"),
    ("age", 21),
    ("branch", "CSE")
]

student = dict(pairs)

print("Dictionary from List:", student)

# Using zip() to combine two lists into a dictionary.
keys = ["name", "age", "branch"]
values = ["Priya", 20, "ECE"]

student = dict(zip(keys, values))

print("Dictionary using zip():", student)


# ------------------------------------------------------------
# 15. BUILT-IN FUNCTIONS WITH DICTIONARIES
# ------------------------------------------------------------

marks = {
    "Maths": 90,
    "Science": 85,
    "English": 95
}

# Finding the number of key-value pairs.
print("Length:", len(marks))

# Finding the maximum key.
print("Maximum Key:", max(marks))

# Finding the minimum key.
print("Minimum Key:", min(marks))

# Finding the sum of dictionary values.
print("Total Marks:", sum(marks.values()))
