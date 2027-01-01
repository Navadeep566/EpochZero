# Encapsulation in Python

## 1. Introduction

Encapsulation is one of the four fundamental principles of Object-Oriented Programming (OOP).

It is the process of combining data (attributes) and methods that operate on that data into a single unit called a **class**, while controlling access to the internal state of an object.

In Python, encapsulation helps us protect data from accidental modification and provides controlled ways to access and update attributes.

### Why do we need Encapsulation?

- Protects internal data from accidental modification.
- Provides controlled access to attributes.
- Allows validation before modifying data.
- Improves code organization and maintainability.
- Hides unnecessary implementation details.

---

## 2. Access Modifiers in Python

Python uses naming conventions to represent three levels of access.

### A. Public Members

- Public attributes and methods can be accessed from anywhere.
- No underscore is required.
- They can be accessed and modified directly.

**Syntax:**

```python
self.name = name
```

### B. Protected Members

- Protected members are represented using a single underscore `_`.
- They are intended for internal use within a class and its subclasses.
- Python does not strictly restrict external access.

**Syntax:**

```python
self._salary = salary
```

### C. Private Members

- Private-style members are represented using double underscores `__`.
- Python applies name mangling to these attributes.
- They cannot normally be accessed directly using their original names outside the class.

**Syntax:**

```python
self.__balance = balance
```

### Comparison

| Access Type | Syntax   | Intended Accessibility    |
| ----------- | -------- | ------------------------- |
| Public      | `name`   | Anywhere                  |
| Protected   | `_name`  | Class and subclasses      |
| Private     | `__name` | Within the defining class |

**Note:** Python does not have strict access modifiers like Java. These conventions communicate intended usage rather than enforce complete security.

---

## 3. Name Mangling

Name mangling is a mechanism in Python that transforms attribute names beginning with double underscores.

For example:

```python
self.__balance = 5000
```

Python internally transforms the attribute name into:

```python
self._BankAccount__balance
```

**Why is name mangling used?**

- Prevents accidental access to private-style attributes.
- Helps avoid naming conflicts in inheritance.
- Makes accidental overriding of attributes less likely.

Name mangling is not a security mechanism.

---

## 4. Getters and Setters

Getters and setters are methods used to access and modify private attributes.

### Getter

A getter retrieves the value of a private attribute.

```python
def get_balance(self):
    return self.__balance
```

### Setter

A setter modifies the value of a private attribute.

```python
def set_balance(self, new_balance):
    if new_balance >= 0:
        self.__balance = new_balance
```

**Advantages:**

- Controlled access to internal data.
- Validation before updating values.
- Better control over object state.

---

## 5. Property Decorator

The `@property` decorator allows us to access a method like a normal attribute.

It provides a cleaner alternative to traditional getter and setter methods.

### Getter using @property

```python
@property
def salary(self):
    return self.__salary
```

### Setter using @property

```python
@salary.setter
def salary(self, new_salary):
    if new_salary > 0:
        self.__salary = new_salary
```

### Usage

```python
employee = Employee(50000)

# Getter
print(employee.salary)

# Setter
employee.salary = 60000
```

**Advantages:**

- Cleaner syntax.
- Supports validation.
- Maintains controlled access.
- Allows internal implementation changes without changing the public interface.

---

## 6. Encapsulation with Validation

One of the major advantages of encapsulation is validating data before modifying an object's internal state.

For example, in a banking application:

- Deposit amount must be positive.
- Withdrawal amount must be positive.
- Withdrawal amount must not exceed the available balance.
- Initial balance must not be negative.

Validation ensures that an object maintains valid data.

---

## 7. Read-Only Attributes

Sometimes we want users to access an attribute but prevent them from modifying it through the public interface.

We can achieve this using `@property` without defining a setter.

```python
class Student:
    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name
```

Usage:

```python
student = Student("Rahul")

print(student.name)

# Raises AttributeError
# student.name = "Arjun"
```

---

## 8. Data Hiding

Data hiding means restricting direct access to an object's internal data and exposing only the necessary operations through public methods.

For example, an ATM application should not allow users to directly modify their account balance.

Instead, operations such as checking balance, depositing money, and withdrawing money should be handled through controlled methods.

**Benefits:**

- Protects internal state.
- Reduces accidental modifications.
- Provides a clear interface.
- Improves maintainability.

---

## 9. Real-World Applications of Encapsulation

Encapsulation is commonly used in:

1. **Banking Systems:** Protecting account balances and controlling withdrawals.
2. **E-commerce Applications:** Managing product prices, stock, and purchases.
3. **Hospital Management Systems:** Managing patient information and billing.
4. **Employee Management Systems:** Controlling salary and employee information.
5. **ATM Systems:** Protecting PINs and account operations.

---

## 10. Programs Covered

All concepts are implemented in a single Python file.

File: `encapsulation.py`

| No. | Concept              | Description                                   |
| --- | -------------------- | --------------------------------------------- |
| 01  | Public Members       | Accessing and modifying public attributes     |
| 02  | Protected Members    | Understanding single underscore convention    |
| 03  | Private Members      | Using double underscore attributes            |
| 04  | Name Mangling        | Understanding Python's name transformation    |
| 05  | Getters and Setters  | Controlled access to private attributes       |
| 06  | Property Decorator   | Using `@property` and setter                  |
| 07  | Validation           | Validating data before modification           |
| 08  | Read-Only Attributes | Creating properties without setters           |
| 09  | Data Hiding          | Restricting direct access to internal data    |
| 10  | Real-World Example   | Implementing encapsulation in a product store |

---

## 11. Key Takeaways

- Encapsulation combines data and methods inside a class.
- Public members are accessible from anywhere.
- Protected members use a single underscore `_`.
- Private-style members use double underscores `__`.
- Name mangling transforms private-style attribute names.
- Getters and setters provide controlled access to data.
- The `@property` decorator provides cleaner attribute access.
- Validation helps maintain valid object states.
- Data hiding reduces accidental modification of internal data.

**Final Thought:**

Encapsulation helps us build organized, maintainable, and reliable applications by controlling how objects expose and modify their internal data.

---

## Next Topic

**Inheritance in Python**

Inheritance allows one class to reuse attributes and methods from another class, promoting code reusability and reducing duplication.
