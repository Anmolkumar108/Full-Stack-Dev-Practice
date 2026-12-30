"""
================================================================================
              PYTHON OOP (OBJECT-ORIENTED PROGRAMMING)
================================================================================
Author      : Anmol Kumar
Topic       : OOP Fundamentals, Classes, Objects, Variables & Methods
Language    : Python
================================================================================
"""


# ==============================================================================
# 1. WHAT IS OOP (OBJECT-ORIENTED PROGRAMMING)?
# ==============================================================================

"""
OOP stands for Object-Oriented Programming.

It is a programming paradigm in which we organize code using classes and objects.

OOP helps us to:
1. Reuse code.
2. Organize code properly.
3. Maintain code easily.
4. Represent real-world entities in programming.

The Four Pillars of OOP:

1. Encapsulation  -> Wrapping data and methods into a single unit.
2. Inheritance    -> Acquiring properties and methods from another class.
3. Polymorphism   -> One interface with multiple behaviours.
4. Abstraction    -> Hiding implementation details and showing essential features.

Note:
Detailed concepts of these four pillars are covered in separate files.
"""


# ==============================================================================
# 2. CLASS AND OBJECT
# ==============================================================================

"""
CLASS:
A class is a blueprint or template used to create objects.

OBJECT:
An object is an instance of a class.

A class contains:
1. Attributes (Variables)
2. Methods (Functions)

Object creation is also called Instantiation.
"""

print("\n--- Class and Object ---")


class Student:

    # Class Attribute
    college = "SIT"

    # Instance Method
    def student_info(self):
        print("This is Student Information.")


# Creating Object
student1 = Student()

# Accessing Class Attribute
print("College:", student1.college)

# Calling Method
student1.student_info()


# ==============================================================================
# 3. GLOBAL VARIABLE AND LOCAL VARIABLE
# ==============================================================================

"""
GLOBAL VARIABLE:
A variable declared outside all functions and classes.

It can be accessed from different parts of the program.

LOCAL VARIABLE:
A variable declared inside a function or method.

Its scope is limited to that function.
"""

print("\n--- Global and Local Variables ---")


student_name = "Anmol"  # Global Variable


class Student:

    def show(self):

        college_name = "SIT"  # Local Variable

        print("Global Variable:", student_name)
        print("Local Variable:", college_name)


obj = Student()
obj.show()


# ==============================================================================
# 4. CLASS VARIABLE
# ==============================================================================

"""
Definition:
A variable declared inside a class but outside all methods
is called a Class Variable.

Important Points:
1. It belongs to the class.
2. It is shared by all instances by default.
3. It can be accessed using the class name or object name.
"""

print("\n--- Class Variable ---")


class Student:

    college = "SIT"


student1 = Student()
student2 = Student()

print(student1.college)
print(student2.college)
print(Student.college)


# ==============================================================================
# 5. INSTANCE VARIABLE
# ==============================================================================

"""
Definition:
A variable associated with a particular object is called an Instance Variable.

Important Points:
1. Every object can have its own instance variables.
2. Usually created using self.
3. Different objects can store different values.
"""

print("\n--- Instance Variable ---")


class Student:

    def __init__(self, name, age):

        self.name = name
        self.age = age


student1 = Student("Anmol", 19)
student2 = Student("Sonu", 20)

print(student1.name)
print(student1.age)

print(student2.name)
print(student2.age)


# ==============================================================================
# 6. CONSTRUCTOR (__init__)
# ==============================================================================

"""
Definition:
__init__() is a special initialization method automatically called
after an object has been created.

It is commonly called the constructor in Python.

Uses:
1. Initialize object attributes.
2. Assign values during object creation.
3. Avoid manually assigning initial values.

Types commonly discussed:
1. Default Constructor
2. Parameterized Constructor

Note:
Technically, __new__() creates the object and __init__() initializes it.
"""

print("\n--- Constructor ---")


class Employee:

    # Parameterized Constructor
    def __init__(self, name, salary, department):

        self.name = name
        self.salary = salary
        self.department = department

    def show(self):

        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


employee1 = Employee("Anmol", 25000, "IT")

employee1.show()


# Default Values in Constructor

class Student:

    def __init__(self, name="Unknown", age=0):

        self.name = name
        self.age = age


student1 = Student()

print(student1.name)
print(student1.age)


# ==============================================================================
# 7. SELF KEYWORD
# ==============================================================================

"""
Definition:
self represents the current instance of a class.

Uses:
1. Access instance variables.
2. Access instance methods.
3. Assign values to the current object.

Note:
self is not a reserved Python keyword.
It is a naming convention.
"""

print("\n--- Self Keyword ---")


class Student:

    def __init__(self, name):

        self.name = name

    def show(self):

        print("Student Name:", self.name)


student1 = Student("Anmol")
student2 = Student("Sonu")

student1.show()
student2.show()


# ==============================================================================
# 8. TYPES OF METHODS IN PYTHON OOP
# ==============================================================================

"""
There are three commonly used types of methods:

1. Instance Method
2. Class Method
3. Static Method
"""


# ------------------------------------------------------------------------------
# 8.1 INSTANCE METHOD
# ------------------------------------------------------------------------------

"""
Definition:
An Instance Method works with instance data.

It takes self as its first parameter.
"""

print("\n--- Instance Method ---")


class Student:

    def __init__(self, name):

        self.name = name

    def show(self):

        print("Name:", self.name)


obj = Student("Anmol")
obj.show()


# ------------------------------------------------------------------------------
# 8.2 CLASS METHOD
# ------------------------------------------------------------------------------

"""
Definition:
A Class Method works with class-level data.

It uses the @classmethod decorator.

cls represents the class itself.
"""

print("\n--- Class Method ---")


class Student:

    college = "SIT"

    @classmethod
    def show_college(cls):

        print("College:", cls.college)


Student.show_college()


# ------------------------------------------------------------------------------
# 8.3 STATIC METHOD
# ------------------------------------------------------------------------------

"""
Definition:
A Static Method does not automatically receive self or cls.

It uses the @staticmethod decorator.

It is useful for utility operations related to a class.
"""

print("\n--- Static Method ---")


class Calculator:

    @staticmethod
    def add(a, b):

        return a + b


print("Addition:", Calculator.add(10, 20))


# ==============================================================================
# 9. CLASS VARIABLE VS INSTANCE VARIABLE
# ==============================================================================

"""
CLASS VARIABLE:
- Associated with the class.
- Shared by instances by default.
- Declared outside methods.

INSTANCE VARIABLE:
- Associated with an individual object.
- Each object can have its own values.
- Usually declared using self.
"""

print("\n--- Class vs Instance Variable ---")


class Student:

    college = "SIT"

    def __init__(self, name):

        self.name = name


student1 = Student("Anmol")
student2 = Student("Sonu")

print("Student 1:", student1.name, student1.college)
print("Student 2:", student2.name, student2.college)


# ==============================================================================
# 10. OBJECT STATE, BEHAVIOUR AND IDENTITY
# ==============================================================================

"""
Every object has three important characteristics:

1. State:
   Data or attributes stored inside an object.

2. Behaviour:
   Actions performed by an object using methods.

3. Identity:
   Unique identity of an object during its lifetime.
"""

print("\n--- Object State, Behaviour and Identity ---")


class Student:

    def __init__(self, name, age):

        self.name = name
        self.age = age

    def study(self):

        print(self.name, "is studying.")


obj = Student("Anmol", 19)

# State
print("State:", obj.name, obj.age)

# Behaviour
obj.study()

# Identity
print("Identity:", id(obj))


# ==============================================================================
# 11. ACCESSING AND MODIFYING ATTRIBUTES
# ==============================================================================

"""
We can access and modify object attributes using the dot operator (.).
"""

print("\n--- Accessing and Modifying Attributes ---")


class Student:

    def __init__(self, name, age):

        self.name = name
        self.age = age


obj = Student("Anmol", 19)

# Accessing
print(obj.name)
print(obj.age)

# Modifying
obj.name = "Anmol Kumar"
obj.age = 20

print(obj.name)
print(obj.age)


# ==============================================================================
# 12. DYNAMIC ATTRIBUTE CREATION
# ==============================================================================

"""
Definition:
Python allows us to add new attributes to an object
even after the object has been created.

This is called Dynamic Attribute Creation.
"""

print("\n--- Dynamic Attribute Creation ---")


class Student:
    pass


obj = Student()

obj.name = "Anmol"
obj.age = 19

print(obj.name)
print(obj.age)


# ==============================================================================
# 13. BUILT-IN ATTRIBUTE FUNCTIONS
# ==============================================================================

"""
Python provides useful built-in functions to work with object attributes.

1. getattr()  -> Access an attribute dynamically.
2. setattr()  -> Create or modify an attribute.
3. hasattr()  -> Check whether an attribute exists.
4. delattr()  -> Delete an attribute.
"""

print("\n--- Attribute Functions ---")


class Student:

    name = "Anmol"


obj = Student()

# getattr()
print(getattr(obj, "name"))

# setattr()
setattr(obj, "age", 19)

print(obj.age)

# hasattr()
print(hasattr(obj, "name"))
print(hasattr(obj, "salary"))

# delattr()
delattr(obj, "age")

print(hasattr(obj, "age"))


# ==============================================================================
# 14. DEL KEYWORD
# ==============================================================================

"""
Definition:
The del keyword is used to delete variables or object attributes.

It removes the specified name or attribute.
"""

print("\n--- Del Keyword ---")


class Student:

    name = "Anmol"
    age = 19


obj = Student()

del obj.age

print(obj.name)

# print(obj.age)  # AttributeError


# ==============================================================================
# 15. TYPE(), ID() AND DIR() FUNCTIONS
# ==============================================================================

"""
1. type():
   Returns the type or class of an object.

2. id():
   Returns the identity of an object.

3. dir():
   Returns a list of available attribute and method names.
"""

print("\n--- Type, ID and DIR ---")


class Student:

    name = "Anmol"

    def show(self):
        print("Hello")


obj = Student()

print("Type:", type(obj))
print("Identity:", id(obj))
print("Attributes and Methods:", dir(obj))


# ==============================================================================
# 16. __STR__() METHOD
# ==============================================================================

"""
Definition:
__str__() defines a human-readable string representation of an object.

It is automatically called by print().
"""

print("\n--- __str__ Method ---")


class Student:

    def __init__(self, name, age):

        self.name = name
        self.age = age

    def __str__(self):

        return f"Name: {self.name}, Age: {self.age}"


obj = Student("Anmol", 19)

print(obj)


# ==============================================================================
# 17. __REPR__() METHOD
# ==============================================================================

"""
Definition:
__repr__() defines the official or developer-oriented
string representation of an object.

It is useful for debugging and object inspection.
"""

print("\n--- __repr__ Method ---")


class Student:

    def __init__(self, name, age):

        self.name = name
        self.age = age

    def __repr__(self):

        return f"Student(name={self.name!r}, age={self.age!r})"


obj = Student("Anmol", 19)

print(repr(obj))


# ==============================================================================
# 18. OBJECT CREATION AND INITIALIZATION
# ==============================================================================

"""
Python uses two important methods during normal object creation:

1. __new__():
   Creates and returns a new object.

2. __init__():
   Initializes the newly created object.

Normally, developers use __init__() and do not need to override __new__().
"""

print("\n--- Object Creation and Initialization ---")


class Student:

    def __new__(cls):

        print("Object Created")

        return super().__new__(cls)

    def __init__(self):

        print("Object Initialized")


obj = Student()


# ==============================================================================
# 19. IMPORTANT OOP TERMINOLOGY
# ==============================================================================

"""
1. Class:
   A blueprint used to create objects.

2. Object:
   An instance of a class.

3. Attribute:
   A variable associated with a class or object.

4. Method:
   A function defined inside a class.

5. Instance:
   An individual object created from a class.

6. Instantiation:
   The process of creating an object.

7. self:
   Reference to the current instance.

8. cls:
   Reference to the class inside a class method.

9. Namespace:
   A mapping between names and objects.

10. Decorator:
    A callable that modifies or extends the behaviour of another callable.
"""


# ==============================================================================
# END OF PYTHON OOP BASICS
# ==============================================================================

"""
NEXT TOPICS:

01. OOP Basics          -> Current File
02. Inheritance         -> Separate File
03. Encapsulation       -> Separate File
04. Polymorphism        -> Separate File
05. Abstraction         -> Separate File
"""