# A set is an unordered and mutable collection in Python.
# Sets do not allow duplicate elements.
# Sets do not support indexing or slicing.
# Sets can store elements of different immutable data types.


# ------------------------------------------------------------
# 1. CREATING A SET
# ------------------------------------------------------------

# Creating a set using curly braces
fruits = {"apple", "banana", "orange", "mango"}

print("Original Set:", fruits)

# Creating a set with different data types
mixed_set = {10, "Python", 3.14, True}

print("Mixed Data Type Set:", mixed_set)

# Duplicate elements are automatically removed
numbers = {10, 20, 30, 20, 40, 10}

print("Set without Duplicates:", numbers)

# Creating an empty set
empty_set = set()

print("Empty Set:", empty_set)


# ------------------------------------------------------------
# 2. ACCESSING SET ELEMENTS
# ------------------------------------------------------------

# Sets are unordered collections.
# Therefore, we cannot access elements using indexing.

fruits = {"apple", "banana", "orange"}

# The following operations are invalid:
# print(fruits[0])
# print(fruits[1])

# We can access elements by iterating through the set.
for fruit in fruits:
    print(fruit)


# ------------------------------------------------------------
# 3. ADDING ELEMENTS TO A SET
# ------------------------------------------------------------

fruits = {"apple", "banana", "orange"}

# add() adds a single element to the set.
fruits.add("mango")

print("After Adding One Element:", fruits)

# Adding an already existing element does not create a duplicate.
fruits.add("apple")

print("After Adding Duplicate:", fruits)

# update() adds multiple elements to a set.
fruits.update(["grapes", "pineapple"])

print("After Updating Set:", fruits)


# ------------------------------------------------------------
# 4. REMOVING ELEMENTS FROM A SET
# ------------------------------------------------------------

fruits = {"apple", "banana", "orange", "mango"}

# remove() removes the specified element.
fruits.remove("banana")

print("After remove():", fruits)

# discard() removes an element if it exists.
fruits.discard("orange")

print("After discard():", fruits)

# discard() does not produce an error if the element is absent.
fruits.discard("grapes")

print("After Discarding Missing Element:", fruits)

# pop() removes and returns an arbitrary element.
removed_element = fruits.pop()

print("Removed Element:", removed_element)
print("After pop():", fruits)

# clear() removes all elements from the set.
fruits.clear()

print("After clear():", fruits)


# ------------------------------------------------------------
# 5. SET OPERATIONS - UNION
# ------------------------------------------------------------

# Union combines all unique elements from two sets.

set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

result = set_a.union(set_b)

print("Union:", result)

# Union can also be performed using the | operator.
result = set_a | set_b

print("Union using |:", result)


# ------------------------------------------------------------
# 6. SET OPERATIONS - INTERSECTION
# ------------------------------------------------------------

# Intersection returns common elements from both sets.

set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

result = set_a.intersection(set_b)

print("Intersection:", result)

# Intersection can also be performed using &.
result = set_a & set_b

print("Intersection using &:", result)


# ------------------------------------------------------------
# 7. SET OPERATIONS - DIFFERENCE
# ------------------------------------------------------------

# Difference returns elements present in the first set
# but not present in the second set.

set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

result = set_a.difference(set_b)

print("Difference (A - B):", result)

# Difference can also be performed using -.
result = set_a - set_b

print("Difference using -:", result)

# Reverse difference
print("Difference (B - A):", set_b - set_a)


# ------------------------------------------------------------
# 8. SET OPERATIONS - SYMMETRIC DIFFERENCE
# ------------------------------------------------------------

# Symmetric difference returns elements present in either set,
# but not in both sets.

set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

result = set_a.symmetric_difference(set_b)

print("Symmetric Difference:", result)

# Symmetric difference can also use ^.
result = set_a ^ set_b

print("Symmetric Difference using ^:", result)


# ------------------------------------------------------------
# 9. CHECKING MEMBERSHIP IN A SET
# ------------------------------------------------------------

fruits = {"apple", "banana", "orange"}

# Checking whether an element exists.
print("Is apple present?", "apple" in fruits)

# Checking whether an element does not exist.
print("Is mango absent?", "mango" not in fruits)


# ------------------------------------------------------------
# 10. SET COMPARISON METHODS
# ------------------------------------------------------------

set_a = {10, 20, 30}
set_b = {10, 20}
set_c = {40, 50, 60}

# issubset() checks whether all elements of one set
# are present in another set.
print("Is B a subset of A?", set_b.issubset(set_a))

# issuperset() checks whether a set contains
# all elements of another set.
print("Is A a superset of B?", set_a.issuperset(set_b))

# isdisjoint() checks whether two sets have no common elements.
print("Are A and C disjoint?", set_a.isdisjoint(set_c))


# ------------------------------------------------------------
# 11. ITERATING THROUGH A SET
# ------------------------------------------------------------

languages = {"Python", "Java", "C++", "JavaScript"}

# Using a for loop
for language in languages:
    print(language)

# Using len() to find the number of elements
print("Number of Languages:", len(languages))


# ------------------------------------------------------------
# 12. FROZEN SET
# ------------------------------------------------------------

# A frozenset is an immutable version of a set.
# Elements cannot be added or removed after creation.

numbers = frozenset({10, 20, 30, 40})

print("Frozen Set:", numbers)

# The following operations are invalid:
# numbers.add(50)
# numbers.remove(10)

# Frozensets support set operations.
another_set = frozenset({30, 40, 50, 60})

print("Frozen Set Union:", numbers.union(another_set))
print("Frozen Set Intersection:", numbers.intersection(another_set))


# ------------------------------------------------------------
# 13. CONVERTING LIST, TUPLE AND SET
# ------------------------------------------------------------

# Converting a list into a set.
numbers_list = [10, 20, 30, 20, 40, 10]

numbers_set = set(numbers_list)

print("List Converted to Set:", numbers_set)

# Duplicate elements are automatically removed.

# Converting a tuple into a set.
numbers_tuple = (10, 20, 30, 20, 40)

numbers_set = set(numbers_tuple)

print("Tuple Converted to Set:", numbers_set)

# Converting a set into a list.
fruits_set = {"apple", "banana", "orange"}

fruits_list = list(fruits_set)

print("Set Converted to List:", fruits_list)


# ------------------------------------------------------------
# 14. BUILT-IN FUNCTIONS WITH SETS
# ------------------------------------------------------------

numbers = {10, 20, 30, 40, 50}

# Finding the number of elements.
print("Length:", len(numbers))

# Finding the maximum element.
print("Maximum:", max(numbers))

# Finding the minimum element.
print("Minimum:", min(numbers))

# Finding the sum of elements.
print("Sum:", sum(numbers))

# Sorting a set returns a list.
print("Sorted Set:", sorted(numbers))