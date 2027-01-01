
# ENCAPSULATION IN PYTHON
 
# Encapsulation is an OOP principle that combines data
# (attributes) and methods into a single class.



# 1. PUBLIC MEMBERS

# Public attributes and methods can be accessed from anywhere.
# No underscore is required.
#


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student = Student("Rahul", 21)

# Accessing public attributes
print(student.name)
print(student.age)

# Modifying public attributes
student.name = "Arjun"
student.display()


# 2. PROTECTED MEMBERS
 

# A single underscore (_) indicates a protected member.
# It is a naming convention, not strict access restriction.
# Protected members are intended for internal use and subclasses.
#


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

    def display_salary(self):
        print("Salary:", self._salary)


class Manager(Employee):
    def show_salary(self):
        print("Manager Salary:", self._salary)


employee = Employee("Rahul", 50000)
employee.display_salary()

# Technically accessible, but not recommended as public API
print(employee._salary)

manager = Manager("Arjun", 80000)
manager.show_salary()


# 3. PRIVATE MEMBERS
#
# Double underscore (__) indicates a private-style member.

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def display_balance(self):
        print("Balance:", self.__balance)


account = BankAccount("Rahul", 50000)

print(account.account_holder)
account.display_balance()


# 5. GETTERS AND SETTERS

# Getter: Retrieves a private attribute's value.
# Setter: Modifies a private attribute's value.


class Patient:
    def __init__(self, name, age, bill):
        self.name = name
        self.age = age
        self.__bill = bill

    # Getter
    def get_bill(self):
        return self.__bill

    # Setter
    def set_bill(self, new_bill):
        if new_bill >= 0:
            self.__bill = new_bill
        else:
            print("Bill cannot be negative!")


patient = Patient("Rahul", 32, 4500)

print(patient.get_bill())

patient.set_bill(5000)
print(patient.get_bill())

patient.set_bill(-100)


# 6. PROPERTY DECORATOR


class Product:
    def __init__(self, price):
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive!")


product = Product(5000)

# Getter
print(product.price)

# Setter
product.price = 6000
print(product.price)

product.price = -100


# 7. ENCAPSULATION WITH VALIDATION

#
# Encapsulation allows us to validate data before modifying
# the internal state of an object.


class SavingsAccount:
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.__balance += amount
            print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")

        elif amount > self.__balance:
            print("Insufficient balance!")

        else:
            self.__balance -= amount
            print("Withdrawal successful!")


savings = SavingsAccount(10000)

savings.deposit(5000)
savings.withdraw(3000)

print("Final Balance:", savings.get_balance())


# 8. READ-ONLY ATTRIBUTES

# A property without a setter provides read-only access
# through the public property interface.
#
class CollegeStudent:
    def __init__(self, name, roll_number):
        self.__name = name
        self.__roll_number = roll_number

    @property
    def name(self):
        return self.__name

    @property
    def roll_number(self):
        return self.__roll_number


student = CollegeStudent("Rahul", 101)

print(student.name)
print(student.roll_number)


# 9. DATA HIDING

# Data hiding means keeping internal implementation details
# behind a controlled public interface.
#


class ATM:
    def __init__(self, pin, balance):
        self.__pin = pin
        self.__balance = balance

    def verify_pin(self, entered_pin):
        return self.__pin == entered_pin

    def check_balance(self, entered_pin):
        if self.verify_pin(entered_pin):
            return self.__balance

        return "Invalid PIN!"

    def withdraw(self, entered_pin, amount):
        if not self.verify_pin(entered_pin):
            return "Invalid PIN!"

        if amount <= 0:
            return "Invalid amount!"

        if amount > self.__balance:
            return "Insufficient balance!"

        self.__balance -= amount
        return "Withdrawal successful!"


atm = ATM(1234, 25000)

print(atm.check_balance(1234))
print(atm.withdraw(1234, 5000))
print(atm.check_balance(1234))


# 10. REAL-WORLD EXAMPLE - PRODUCT STORE

# Combining:
# - Public attributes
# - Private attributes
# - Property decorator
# - Getters
# - Setters
# - Validation
# - Controlled modification


class StoreProduct:
    def __init__(self, name, price, quantity):
        self.name = name
        self.__price = price
        self.__quantity = quantity

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive!")

    @property
    def quantity(self):
        return self.__quantity

    def purchase(self, amount):
        if amount <= 0:
            print("Invalid quantity!")

        elif amount > self.__quantity:
            print("Insufficient stock!")

        else:
            self.__quantity -= amount
            print("Purchase successful!")

    def display_product(self):
        print("Product:", self.name)
        print("Price:", self.__price)
        print("Available Quantity:", self.__quantity)


laptop = StoreProduct("Laptop", 60000, 10)

laptop.display_product()

laptop.price = 55000
laptop.purchase(2)

laptop.display_product()
