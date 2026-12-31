# OBJECT-ORIENTED PROGRAMMING (OOP) IN PYTHON

# 1. CREATING A CLASS AND OBJECTS

class Student:
    pass


# Creating objects
student1 = Student()
student2 = Student()

print("Student 1:", student1)
print("Student 2:", student2)


# 2. CONSTRUCTOR AND SELF KEYWORD

class Student:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)


# Creating objects
student1 = Student("Rahul", 20, "CSE")
student2 = Student("Priya", 21, "ECE")

student1.display_details()
print("----------")
student2.display_details()


# 3. INSTANCE VARIABLES AND CLASS VARIABLES

class Employee:
    # Class variable (shared by all objects)
    company_name = "TechSolutions"

    def __init__(self, name, salary):
        # Instance variables (belong to individual objects)
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Company:", self.company_name)


emp1 = Employee("Rahul", 35000)
emp2 = Employee("Priya", 45000)

emp1.display_details()
print("----------")
emp2.display_details()


# 4. INSTANCE METHODS

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    # Instance method uses self
    def display_product(self):
        print("Product:", self.name)
        print("Price:", self.price)


product1 = Product("Laptop", 55000)
product2 = Product("Keyboard", 1500)

product1.display_product()
print("----------")
product2.display_product()


# 5. CLASS METHODS

class Employee:
    company_name = "TechSolutions"
    total_employees = 0

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

        # Increment class variable whenever an object is created
        Employee.total_employees += 1

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)
        print("Company:", self.company_name)

    # Class method uses cls
    @classmethod
    def change_company_name(cls, new_name):
        cls.company_name = new_name

    @classmethod
    def display_total_employees(cls):
        print("Total Employees:", cls.total_employees)


emp1 = Employee("Rahul", 35000, "AI")
emp2 = Employee("Priya", 45000, "MERN")

emp1.display_details()
print("----------")

emp2.display_details()
print("----------")

# Changing the class variable
Employee.change_company_name("Google")

# Existing objects also access the updated class variable
emp1.display_details()
print("----------")

emp2.display_details()

Employee.display_total_employees()


# 6. STATIC METHODS

class Calculator:

    # Static method does not receive self or cls
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def calculate_discount(price, discount):
        final_price = price - (price * discount / 100)
        return final_price


print("Addition:", Calculator.add(10, 20))
print("Multiplication:", Calculator.multiply(5, 4))
print("Discounted Price:", Calculator.calculate_discount(1000, 20))
