
# ============================================================
#                    PYTHON LISTS
# ============================================================

# A list is an ordered and mutable collection in Python.
# Lists allow duplicate elements and different data types.


# ------------------------------------------------------------
# 1. CREATING A LIST
# ------------------------------------------------------------

fruits = ["apple", "banana", "orange", "mango", "grapes"]

print("Original List:", fruits)


# ------------------------------------------------------------
# 2. ACCESSING LIST ELEMENTS (INDEXING)
# ------------------------------------------------------------

print("First Fruit:", fruits[0])
print("Second Fruit:", fruits[1])
print("Last Fruit:", fruits[4])


# ------------------------------------------------------------
# 3. NEGATIVE INDEXING
# ------------------------------------------------------------

print("Last Element:", fruits[-1])
print("Second Last Element:", fruits[-2])


# ------------------------------------------------------------
# 4. LIST SLICING
# ------------------------------------------------------------

print("First Three Fruits:", fruits[0:3])
print("Fruits from Index 2:", fruits[2:])
print("Fruits Before Index 3:", fruits[:3])
print("All Fruits:", fruits[:])
print("Every Second Fruit:", fruits[::2])
print("Reversed List:", fruits[::-1])


# ------------------------------------------------------------
# 5. MODIFYING LIST ELEMENTS
# ------------------------------------------------------------

fruits[1] = "watermelon"

print("After Modifying:", fruits)


# ------------------------------------------------------------
# 6. ADDING ELEMENTS TO A LIST
# ------------------------------------------------------------

# append() - Adds an element at the end

fruits.append("pineapple")
print("After append():", fruits)

# insert() - Adds an element at a specific index

fruits.insert(1, "kiwi")
print("After insert():", fruits)

# extend() - Adds multiple elements to the list

fruits.extend(["papaya", "guava"])
print("After extend():", fruits)


# ------------------------------------------------------------
# 7. REMOVING ELEMENTS FROM A LIST
# ------------------------------------------------------------

# remove() - Removes the first matching element

fruits.remove("orange")
print("After remove():", fruits)

# pop() - Removes and returns an element

removed_fruit = fruits.pop()
print("Removed Element:", removed_fruit)
print("After pop():", fruits)

# del - Deletes an element using its index

del fruits[0]
print("After del:", fruits)

# clear() - Removes all elements

# fruits.clear()
# print("After clear():", fruits)


# ------------------------------------------------------------
# 8. FINDING THE LENGTH OF A LIST
# ------------------------------------------------------------

print("Number of Fruits:", len(fruits))


# ------------------------------------------------------------
# 9. SEARCHING ELEMENTS IN A LIST
# ------------------------------------------------------------

print("Is mango present?", "mango" in fruits)
print("Is apple absent?", "apple" not in fruits)

# index() - Returns the index of an element

print("Index of Mango:", fruits.index("mango"))

# count() - Counts occurrences of an element

print("Count of Mango:", fruits.count("mango"))


# ------------------------------------------------------------
# 10. ITERATING THROUGH A LIST
# ------------------------------------------------------------

# Using a for loop

for fruit in fruits:
    print(fruit)

# Using enumerate() - Provides index and element

for index, fruit in enumerate(fruits):
    print(index, fruit)


# ------------------------------------------------------------
# 11. SORTING A LIST
# ------------------------------------------------------------

# sort() - Sorts the original list in ascending order

fruits.sort()
print("Ascending Order:", fruits)

# reverse() - Reverses the current list

fruits.reverse()
print("After reverse():", fruits)

# sorted() - Returns a new sorted list

sorted_fruits = sorted(fruits)
print("Using sorted():", sorted_fruits)


# ------------------------------------------------------------
# 12. COPYING A LIST
# ------------------------------------------------------------

# copy() - Creates a shallow copy of the list

copied_fruits = fruits.copy()

print("Original List:", fruits)
print("Copied List:", copied_fruits)


# ------------------------------------------------------------
# 13. LIST CONCATENATION
# ------------------------------------------------------------

more_fruits = ["cherry", "strawberry"]

combined_fruits = fruits + more_fruits

print("Combined List:", combined_fruits)


# ------------------------------------------------------------
# 14. LIST REPETITION
# ------------------------------------------------------------

repeated_list = more_fruits * 3

print("Repeated List:", repeated_list)


# ------------------------------------------------------------
# 15. NESTED LISTS
# ------------------------------------------------------------

nested_fruits = [
    ["apple", "banana"],
    ["orange", "mango"],
    ["grapes", "kiwi"]
]

print("Nested List:", nested_fruits)

# Accessing elements from nested lists

print("First Inner List:", nested_fruits[0])
print("Element from First Inner List:", nested_fruits[0][1])


# ------------------------------------------------------------
# 16. LIST COMPREHENSION
# ------------------------------------------------------------

# Creating a new list using a shorter syntax

fruit_names = ["apple", "banana", "mango", "orange"]

uppercase_fruits = [fruit.upper() for fruit in fruit_names]

print("Uppercase Fruits:", uppercase_fruits)

# List comprehension with a condition

long_names = [fruit for fruit in fruit_names if len(fruit) > 5]

print("Fruits with More Than 5 Characters:", long_names)


# ------------------------------------------------------------
# 17. BUILT-IN FUNCTIONS WITH LISTS
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

print("Length:", len(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))
print("Sorted:", sorted(numbers))


# ============================================================
#                  END OF PYTHON LISTS
# ============================================================
