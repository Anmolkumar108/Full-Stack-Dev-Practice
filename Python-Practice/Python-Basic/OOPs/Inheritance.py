# ==============================================================================
# 4. WHAT IS INHERITANCE?
# ==============================================================================
"""
Inheritance allows a new class to reuse the variables and methods of an 
existing class. It saves code repetition and builds a parent-child relationship.

Two Roles in Inheritance:
1. Super / Base / Parent Class  -> The existing class whose properties are inherited.
2. Sub / Derived / Child Class  -> The new class that inherits from the Parent class.

Note: Without inheritance, two separate classes cannot access each other's data.
"""


# ==============================================================================
# 5. TYPES OF INHERITANCE IN PYTHON
# ==============================================================================
"""
There are 5 types of Inheritance in OOP:
1. Single Inheritance
2. Multiple Inheritance
3. Multilevel Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance
"""


# ------------------------------------------------------------------------------
# TYPE 1: SINGLE INHERITANCE
# ------------------------------------------------------------------------------
"""
Definition: Only ONE child class inherits from ONE parent class.
Structure : Parent Class ---> Child Class
"""

print("\n--- 3. Single Inheritance ---")


class NareshMahto:
    naresh_mahto_asset = "Aryan's Family Restaurant"


# Sandeep inherits from NareshMahto
class Sandeep(NareshMahto):
    sandeep_asset = "Dosti Biryani Restaurant"


sandeep_obj = Sandeep()
print("Sandeep's Own Asset   :", sandeep_obj.sandeep_asset)
print("Inherited from Parent :", sandeep_obj.naresh_mahto_asset)


# ------------------------------------------------------------------------------
# TYPE 2: MULTIPLE INHERITANCE
# ------------------------------------------------------------------------------
"""
Definition: ONE child class inherits from MORE THAN ONE parent class.
Structure : Parent 1 + Parent 2 ---> Child Class
"""

print("\n--- 4. Multiple Inheritance ---")


class Father:
    father_asset = "Aryan's Family Restaurant"


class Uncle:
    uncle_asset = "Dosti Biryani Restaurant"


# Rommit inherits from both Father and Uncle
class Rommit(Father, Uncle):
    rommit_asset = "KRYSO Music Academy"


rommit_obj = Rommit()
print("From Parent 1 (Father) :", rommit_obj.father_asset)
print("From Parent 2 (Uncle)  :", rommit_obj.uncle_asset)
print("Rommit's Own Asset     :", rommit_obj.rommit_asset)