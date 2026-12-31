
# PART E: FUNCTIONAL PROGRAMMING
# Project: Student Marks Analysis System

from functools import reduce


students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Priya", "marks": 72},
    {"name": "Arjun", "marks": 35},
    {"name": "Sneha", "marks": 90},
    {"name": "Kiran", "marks": 45}
]


# Extract student marks

marks = list(map(lambda student: student["marks"], students))


# 1. MAP()

# Add 5 bonus marks to every student.

updated_marks = list(map(lambda mark: mark + 5, marks))

print("1. MAP()")
print("Original Marks:", marks)
print("Updated Marks:", updated_marks)


# 2. FILTER()

# Find students who scored 40 or above.

passed_students = list(
    filter(lambda student: student["marks"] >= 40, students)
)

print("\n2. FILTER()")

for student in passed_students:
    print(student["name"], "-", student["marks"])


# 3. REDUCE()

# Calculate total marks of all students.

total_marks = reduce(lambda a, b: a + b, marks)

print("\n3. REDUCE()")
print("Total Marks:", total_marks)


# 4. COMMON BUILT-IN FUNCTIONS

print("\n4. BUILT-IN FUNCTIONS")

print("Sum:", sum(marks))
print("Maximum Marks:", max(marks))
print("Minimum Marks:", min(marks))
print("Number of Students:", len(students))
print("Sorted Marks:", sorted(marks))
print("Any Student Scored Above 90:", any(mark > 90 for mark in marks))
print("All Students Passed:", all(mark >= 40 for mark in marks))
