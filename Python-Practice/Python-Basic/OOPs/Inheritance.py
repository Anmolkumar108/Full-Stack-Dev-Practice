# ============================================================
# Python OOP - Part 2
# Topic: Inheritance
# Author: Anmol Kumar
# ============================================================


# ============================================================
# 1. WHAT IS INHERITANCE?
# ============================================================

# Inheritance is an OOP concept in which one class acquires
# the properties and methods of another class.

# The class whose properties are inherited is called:
# Parent Class / Base Class / Super Class.

# The class that inherits properties is called:
# Child Class / Derived Class / Sub Class.

# Benefits of Inheritance:
# 1. Code Reusability
# 2. Reduces Code Duplication
# 3. Makes Code Easier to Maintain


# ============================================================
# 2. SINGLE INHERITANCE
# ============================================================

# When one child class inherits from only one parent class,
# it is called Single Inheritance.

class NareshMahto:

    def father_property(self):
        print("Father's Property")


class Sandeep(NareshMahto):

    def child_property(self):
        print("Child's Property")


obj = Sandeep()

obj.father_property()
obj.child_property()


# ============================================================
# 3. MULTIPLE INHERITANCE
# ============================================================

# When one child class inherits from more than one parent class,
# it is called Multiple Inheritance.

class Father:

    def father_property(self):
        print("Father's Property")


class Uncle:

    def uncle_property(self):
        print("Uncle's Property")


class Rommit(Father, Uncle):

    def child_property(self):
        print("Child's Property")


obj = Rommit()

obj.father_property()
obj.uncle_property()
obj.child_property()


# ============================================================
# 4. MULTILEVEL INHERITANCE
# ============================================================

# When a class inherits from another child class,
# forming a chain of inheritance, it is called Multilevel Inheritance.

class Grandfather:

    def grandfather_property(self):
        print("Grandfather's Property")


class Father(Grandfather):

    def father_property(self):
        print("Father's Property")


class Son(Father):

    def son_property(self):
        print("Son's Property")


obj = Son()

obj.grandfather_property()
obj.father_property()
obj.son_property()


# ============================================================
# 5. HIERARCHICAL INHERITANCE
# ============================================================

# When multiple child classes inherit from the same parent class,
# it is called Hierarchical Inheritance.

class Parent:

    def parent_property(self):
        print("Parent's Property")


class Child1(Parent):

    def child1_property(self):
        print("Child 1 Property")


class Child2(Parent):

    def child2_property(self):
        print("Child 2 Property")


obj1 = Child1()
obj2 = Child2()

obj1.parent_property()
obj1.child1_property()

obj2.parent_property()
obj2.child2_property()


# ============================================================
# 6. HYBRID INHERITANCE
# ============================================================

# When two or more types of inheritance are combined,
# it is called Hybrid Inheritance.

class A:

    def show_a(self):
        print("Class A")


class B(A):

    def show_b(self):
        print("Class B")


class C(A):

    def show_c(self):
        print("Class C")


class D(B, C):

    def show_d(self):
        print("Class D")


obj = D()

obj.show_a()
obj.show_b()
obj.show_c()
obj.show_d()


# ============================================================
# 7. METHOD OVERRIDING
# ============================================================

# When a child class defines a method with the same name
# as a method in its parent class, it is called Method Overriding.

# The child class method is executed when called on a child object.

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


obj = Dog()
obj.sound()


# ============================================================
# 8. super() FUNCTION
# ============================================================

# super() is used to access methods or constructors
# of the parent class from the child class.

class Parent:

    def __init__(self):
        print("Parent Constructor")


class Child(Parent):

    def __init__(self):
        super().__init__()
        print("Child Constructor")


obj = Child()


# super() with a Parent Method

class Parent:

    def show(self):
        print("Parent Method")


class Child(Parent):

    def show(self):
        super().show()
        print("Child Method")


obj = Child()
obj.show()


# ============================================================
# 9. METHOD RESOLUTION ORDER (MRO)
# ============================================================

# MRO defines the order in which Python searches for a method
# in classes, especially in multiple inheritance.

# Python follows the C3 Linearization algorithm to calculate MRO.

class A:

    def show(self):
        print("Class A")


class B(A):

    def show(self):
        print("Class B")


class C(A):

    def show(self):
        print("Class C")


class D(B, C):
    pass


obj = D()

obj.show()

# Display the Method Resolution Order:
print(D.mro())

# Output:
# [D, B, C, A, object]

# Python searches for show() in this order:
# D -> B -> C -> A -> object

# Since B has the show() method, Python executes B's method.


# ============================================================
# 10. CONSTRUCTOR IN INHERITANCE
# ============================================================

# If a child class does not define its own __init__(),
# it can use the constructor inherited from the parent class.

class Parent:

    def __init__(self, name):
        self.name = name

    def show(self):
        print("Name:", self.name)


class Child(Parent):
    pass


obj = Child("Anmol")
obj.show()


# If the child class defines its own __init__(),
# the parent constructor is not automatically called.
# Use super().__init__() to call it.

class Parent:

    def __init__(self, name):
        self.name = name


class Child(Parent):

    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def show(self):
        print("Name:", self.name)
        print("Course:", self.course)


obj = Child("Anmol", "BCA")
obj.show()


# ============================================================
# 11. isinstance()
# ============================================================

# isinstance() checks whether an object belongs to a class
# or any of its parent classes.

class Animal:
    pass


class Dog(Animal):
    pass


obj = Dog()

print(isinstance(obj, Dog))     # True
print(isinstance(obj, Animal))  # True


# ============================================================
# 12. issubclass()
# ============================================================

# issubclass() checks whether one class is a child
# or subclass of another class.

class Animal:
    pass


class Dog(Animal):
    pass


print(issubclass(Dog, Animal))  # True
print(issubclass(Animal, Dog))  # False


# ============================================================
# 13. OBJECT CLASS
# ============================================================

# In Python, every class directly or indirectly inherits
# from the built-in object class.

class Student:
    pass


# Student indirectly inherits from object.

print(issubclass(Student, object))  # True


# ============================================================
# 14. TYPES OF INHERITANCE - SUMMARY
# ============================================================

# 1. Single Inheritance:
#    One child class inherits from one parent class.

# 2. Multiple Inheritance:
#    One child class inherits from multiple parent classes.

# 3. Multilevel Inheritance:
#    A class inherits from another child class, forming a chain.

# 4. Hierarchical Inheritance:
#    Multiple child classes inherit from one parent class.

# 5. Hybrid Inheritance:
#    Combination of two or more inheritance types.


# ============================================================
# END OF INHERITANCE NOTES
# ============================================================
