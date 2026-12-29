"""
================================================================================
📘 PYTHON OOP (OBJECT-ORIENTED PROGRAMMING) — PART 1
================================================================================
Author      : Anmol Kumar
Topic       : OOP Basics, Variables, Classes, Objects & Inheritance
================================================================================
"""

# ==============================================================================
# 1. WHAT IS OOP (OBJECT-ORIENTED PROGRAMMING)?
# ==============================================================================
"""
OOP stands for Object-Oriented Programming.
It is a programming style where we organize our code using "Classes" and "Objects"
to represent real-world things (like a person, car, or restaurant).

The 4 Pillars of OOP:
1. Encapsulation  -> Wrapping data (variables) and methods (functions) into a single unit.
2. Inheritance    -> One class acquiring the properties and behaviors of another class.
3. Polymorphism   -> Using the same function or method name in different ways.
4. Abstraction    -> Hiding complex background details and showing only essential features.
"""


# ==============================================================================
# 2. GLOBAL VARIABLE VS. LOCAL (CLASS/FUNCTION) VARIABLE
# ==============================================================================
"""
- Global Variable : Declared outside a class or function. It can be accessed 
                    anywhere in the program (both inside and outside classes).
- Local Variable  : Declared inside a class or function. Its scope is limited 
                    to that specific class or function.
"""

print("--- 1. Global vs. Local Variable ---")

my_name = "Sonu"  # Global Variable (Accessible everywhere)


class RohanScope:
    rohan_name = "Rohan XYZ"  # Local/Class Variable (Scoped to RohanScope)


print("Global Variable :", my_name)
print("Class Variable  :", RohanScope.rohan_name)
# print(rohan_name)  # ❌ NameError: 'rohan_name' is not defined globally!


# ==============================================================================
# 3. CLASS AND OBJECT
# ==============================================================================
"""
- Class  : A blueprint or template that contains member variables (data) and 
           member functions/methods (actions). No memory is allocated until 
           an object is created.
- Object : A real instance of a class. By creating an object, we can access 
           all variables and methods defined inside that specific class.
"""

print("\n--- 2. Class & Object ---")


class Rohan:
    # Member Variable
    rohan_name = "Rohan XYZ"

    # Member Function (Method)
    def rohan_info(self):
        print("This is Rohan's profile.")


# Creating an Object of class Rohan
rohan_obj = Rohan()

# Accessing class members using the object
print("Name :", rohan_obj.rohan_name)
rohan_obj.rohan_info()