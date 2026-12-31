# Classes and Objects in Python

## 1. Introduction to Object-Oriented Programming (OOP)

Object-Oriented Programming (OOP) is a programming approach in which we organise code using **classes and objects**.

Instead of writing all the code in a single place, OOP allows us to divide a program into smaller, reusable components.

OOP helps us write code that is:

- Reusable
- Organised
- Easy to maintain
- Easy to understand
- Scalable

Python supports Object-Oriented Programming.

## 2. What is a Class?

A **class** is a blueprint or template used to create objects.

It defines the properties (attributes) and behaviours (methods) that its objects can have.

For example, consider a Student class.

A student may have:

- Name
- Age
- Department

A student may perform actions such as:

- Display details
- Attend classes
- Write exams

The class defines these attributes and methods, while individual objects contain their own data.

### Syntax

```python
class Student:
    pass
```

Here:

- `class` is the keyword used to create a class.
- `Student` is the class name.
- `pass` indicates an empty class.

## 3. What is an Object?

An **object** is an instance of a class.

A class acts as a blueprint, while an object is an actual entity created using that blueprint.

For example:

```python
class Student:
    pass

student1 = Student()
student2 = Student()
```

Here:

- `Student` is the class.
- `student1` is the first object.
- `student2` is the second object.

Both objects belong to the same class, but they are separate instances.

## 4. Attributes and Methods

### Attributes

Attributes are variables that store information about an object or a class.

Example:

- Student name
- Student age
- Student department

### Methods

Methods are functions defined inside a class.

They describe the behaviours or actions that objects can perform.

Example:

- Display student details
- Calculate salary
- Update student information

## 5. Constructor (`__init__`)

A constructor is a special method that Python automatically calls when a new object is created.

In Python, `__init__()` is commonly used to initialise an object's attributes.

Example:

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Rahul", 20)
```

Here:

- `__init__()` is called automatically when `student1` is created.
- `name` and `age` receive the supplied values.
- `self.name` and `self.age` store those values in the object.

## 6. Understanding `self`

`self` refers to the current object.

It allows us to access the attributes and methods belonging to that particular object.

Example:

```python
class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

student1 = Student("Rahul")
student2 = Student("Priya")

student1.display()
student2.display()
```

Output:

```text
Rahul
Priya
```

Here:

- When `student1.display()` is called, `self` refers to `student1`.
- When `student2.display()` is called, `self` refers to `student2`.

**Important:** `self` is a naming convention, not a Python keyword. It is the conventional first parameter of an instance method.

## 7. Instance Variables

Instance variables are variables that belong to individual objects.

Each object can have its own values.

Example:

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Rahul", 20)
student2 = Student("Priya", 21)
```

Here:

- `student1.name` is `"Rahul"`.
- `student2.name` is `"Priya"`.
- Each object maintains its own data.

## 8. Class Variables

Class variables are variables declared inside a class but outside its instance methods.

They are associated with the class and are shared through the class by its instances.

Example:

```python
class Student:
    college = "ABC College"

    def __init__(self, name):
        self.name = name

student1 = Student("Rahul")
student2 = Student("Priya")

print(student1.college)
print(student2.college)
```

Output:

```text
ABC College
ABC College
```

Both objects can access the same class variable.

### Difference Between Instance and Class Variables

| Instance Variables                    | Class Variables                           |
| ------------------------------------- | ----------------------------------------- |
| Belong to individual objects          | Belong to the class                       |
| Usually defined using `self`          | Defined inside the class, outside methods |
| Each object can have different values | Shared through the class by instances     |
| Example: student name                 | Example: college name                     |

## 9. Instance Methods

Instance methods are methods that work with individual object data.

They take `self` as their first parameter.

Example:

```python
class Student:
    def __init__(self, name):
        self.name = name

    def display_details(self):
        print("Student Name:", self.name)

student1 = Student("Rahul")
student1.display_details()
```

Here, `display_details()` accesses the name of the object through `self`.

## 10. Class Methods (`@classmethod`)

Class methods are methods that receive the class itself as their first argument.

They use `cls` to refer to the class.

The `@classmethod` decorator is used to define a class method.

They are useful for operations involving class-level data or behaviour.

Example:

```python
class Employee:
    company_name = "TechSolutions"

    @classmethod
    def change_company_name(cls, new_name):
        cls.company_name = new_name

Employee.change_company_name("Google")

print(Employee.company_name)
```

Output:

```text
Google
```

Here:

- `@classmethod` defines a class method.
- `cls` refers to the Employee class.
- `cls.company_name` accesses the class variable.
- The class method changes the company name.

## 11. Static Methods (`@staticmethod`)

Static methods are methods that do not automatically receive `self` or `cls`.

They are defined using the `@staticmethod` decorator.

They are useful for utility operations related to a class that do not need access to instance or class data.

Example:

```python
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))
```

Output:

```text
30
```

Here:

- `@staticmethod` defines a static method.
- The method does not receive `self` or `cls`.
- It performs a calculation using the supplied arguments.

## 12. Difference Between Instance, Class and Static Methods

| Feature                | Instance Method            | Class Method           | Static Method      |
| ---------------------- | -------------------------- | ---------------------- | ------------------ |
| Decorator              | Not required               | `@classmethod`         | `@staticmethod`    |
| First parameter        | `self`                     | `cls`                  | None automatically |
| Works with object data | Yes                        | Not directly           | Not automatically  |
| Works with class data  | Yes, through class access  | Yes                    | Not automatically  |
| Common purpose         | Object-specific operations | Class-level operations | Utility operations |

## 13. Quick Revision

- **Class:** A blueprint used to create objects.
- **Object:** An instance of a class.
- **Attribute:** A variable associated with a class or object.
- **Method:** A function defined inside a class.
- **Constructor:** A special method used to initialise an object.
- **`self`:** Refers to the current object.
- **Instance Variable:** Stores individual object data.
- **Class Variable:** Stores class-level data.
- **Instance Method:** Works with individual object data.
- **Class Method:** Works with class-level operations using `cls`.
- **Static Method:** A utility method that does not automatically receive `self` or `cls`.

## 14. Practical Code Examples

All practical Python implementations of these concepts are available in:

[`01_classes_and_objects.py`](01_classes_and_objects.py)

---

**Learning approach:** Understand the theory, practise the code examples, and apply the concepts through small projects.
