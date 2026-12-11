# ==============================================================================
# 🚀 PYTHON LISTS, SLICING, INPUT & METHODS (COMPLETE NOTES)
# ==============================================================================


# ------------------------------------------------------------------------------
# [1] WHAT IS A LIST IN PYTHON?
# ------------------------------------------------------------------------------
# Definition: A List is a built-in data structure used to store multiple items 
#             (collection of data) inside a single variable.
#
# Key Features of a List:
#   1. Ordered       -> Items have a fixed position (index).
#   2. Mutable       -> You can change, add, or remove items after creation.
#   3. Heterogeneous -> It can store different data types together (int, str, float).
#   4. Syntax        -> Always enclosed within Square Brackets [ ].

# Examples:
paper = ["Rice", "Wheat", "Dal", "Salt", "Oil"]
paper_mixed = ["Rice", 2, "Wheat", 3, "Dal", 3, "Salt", 4, "Oil", 2]

print("Grocery List:", paper)
print("Mixed Data List:", paper_mixed)


# ------------------------------------------------------------------------------
# [2] LIST INDEXING (ACCESSING ELEMENTS)
# ------------------------------------------------------------------------------
# Definition: Indexing means the position or address of an element in a list.
#             It is used to access or print a specific item.
#
# Types of Indexing:
#   (A) Positive Indexing (+ve) -> Starts from 0 (Left to Right).
#   (B) Negative Indexing (-ve) -> Starts from -1 (Right to Left / From the end).

home_members = ["Anmol", "Anurag", "Tridev", "Sonu", "Sandeep", "Himanshu"]
#  +ve Index:      0         1         2        3         4          5
#  -ve Index:     -6        -5        -4       -3        -2         -1

# Positive Indexing Example:
print("First Member (+ve):", home_members[0])      # Output: Anmol

# Negative Indexing Example:
print("3rd Last Member (-ve):", home_members[-3])  # Output: Sonu

# Taking Index from User:
# a = int(input("Enter index number (0 to 4): "))
# print("Selected Item:", paper[a])


# ------------------------------------------------------------------------------
# [3] LIST SLICING (EXTRACTING A PORTION OF A LIST)
# ------------------------------------------------------------------------------
# Definition: Slicing is used to get a sub-list (range of items) from a main list.
#
# Types of Slicing:
#   (A) Two-Parameter Slicing   -> list[start : end]
#   (B) Three-Parameter Slicing -> list[start : end : step]

# Rules for Two-Parameter Slicing [start : end]:
#   -> Default 'start' is always 0.
#   -> The 'end' index is always EXCLUDED (it stops at end - 1).
#   -> If 'end' is empty, it goes till the very last item.

print("From start to index 3:", home_members[:4])    # ['Anmol', 'Anurag', 'Tridev', 'Sonu']
print("From index 1 to 4:", home_members[1:5])       # ['Anurag', 'Tridev', 'Sonu', 'Sandeep']
print("From index 1 to end:", home_members[1:])      # ['Anurag', 'Tridev', 'Sonu', 'Sandeep', 'Himanshu']
print("Full List Copy:", home_members[:])            # Prints complete list

# Rules for Three-Parameter Slicing [start : end : step]:
#   -> 1st Parameter: Starting Point (Default = 0)
#   -> 2nd Parameter: Ending Point (Excluded)
#   -> 3rd Parameter: Step / Gap (Default = 1). Formula for items skipped = (step - 1).

classroom = ["Nibha", "Anmol", "Tridev", "Chirantan", "Vinod", "Anirudh"]

print("All items:", classroom[::])               # ['Nibha', 'Anmol', 'Tridev', 'Chirantan', 'Vinod', 'Anirudh']
print("Skip 1 item (step 2):", classroom[::2])   # ['Nibha', 'Tridev', 'Vinod']
print("Skip 2 items (step 3):", classroom[::3])  # ['Nibha', 'Chirantan']
print("Start at 1, step 2:", classroom[1::2])    # ['Anmol', 'Chirantan', 'Anirudh']
print("Reverse jump from -3:", classroom[-3::-2])# ['Chirantan', 'Anmol']

# Number Slicing & Reversing Trick:
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print("Even numbers:", numbers[::2])             # [0, 2, 4, 6, 8]
print("Reverse with gap:", numbers[::-2])        # [9, 7, 5, 3, 1]
print("Complete Reverse List:", numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]


# ------------------------------------------------------------------------------
# [4] WHAT IS INDENTATION IN PYTHON?
# ------------------------------------------------------------------------------
# Definition: Indentation refers to the spaces or tabs at the beginning of a 
#             code line. Unlike other languages that use { }, Python uses 
#             indentation to define a block of code (like inside if, for, def).
# Note: Standard indentation in Python is 4 spaces (or 1 Tab).

# Correct Example:
if True:
    print("Tridev")  # Properly indented (4 spaces)
    print("Sonu")    # Same block level


# ------------------------------------------------------------------------------
# [5] WHAT IS THE input() FUNCTION?
# ------------------------------------------------------------------------------
# Definition: The input() function is used to take dynamic data from the user.
#
# Important Rule:
#   -> By default, input() ALWAYS returns data as a String (str).
#   -> To take numbers, we use Type Casting keywords like int() or float().

# Example (Uncomment below lines to run interactively):
# name = input("Enter your Name: ")               # Returns String
# age = int(input("Enter your Age: "))            # Converts to Integer
# price = float(input("Enter Decimal Value: "))   # Converts to Float
# print(name, age, price)


# ------------------------------------------------------------------------------
# [6] IMPORTANT LIST METHODS (BUILT-IN FUNCTIONS)
# ------------------------------------------------------------------------------

# 1. append(item) -> Adds a single element at the END of the list.
my_list = [11, 22, 33, 44, 55]
my_list.append(66)
print("After append(66):", my_list)

# 2. extend(iterable) -> Adds MULTIPLE elements at the END of the list.
list_a = [1, 2, 3]
list_a.extend([4, "Tridev", 6])
print("After extend():", list_a)

# 3. insert(index, item) -> Adds an element at a SPECIFIC index position.
list_b = [10, 20, 40, 50]
list_b.insert(2, "Anmol")  # Inserts "Anmol" at index 2
print("After insert():", list_b)

# 4. remove(value) -> Removes the FIRST matching value from the list.
list_c = [11, 22, 33, 22, 44]
list_c.remove(22)
print("After remove(22):", list_c)

# --- Bonus Useful Methods (Added for Complete Knowledge) ---
# 5. pop(index) -> Removes and returns item at given index (default is last item).
# 6. count(value) -> Counts how many times a value appears in the list.
# 7. index(value) -> Returns the index position of the first matching value.
# 8. sort() -> Arranges the list in ascending order.
# 9. reverse() -> Reverses the original list permanently.


# ==============================================================================
# 💻 PRACTICAL LAB QUESTIONS & SOLUTIONS
# ==============================================================================

print("\n--- Q1: Basic List Operations ---")
students = ["Anmol", "Divya", "Anirudh", "Anurag", "Prince"]
print("Students List:", students)
print("First Student:", students[0])
print("Last Student:", students[-1])
print("Total Number of Students:", len(students))


print("\n--- Q2: Modifying & Adding Elements ---")
nums_q2 = [10, 20, 30, 40, 50]
print("Original List:", nums_q2)

nums_q2[1] = 25          # Updating index 1
print("Modified List:", nums_q2)

nums_q2.append(60)       # Adding 60 at the end
print("After appending 60:", nums_q2)

nums_q2.insert(0, 5)     # Inserting 5 at index 0
print("After inserting 5 at start:", nums_q2)


print("\n--- Q3: Searching, Removing & Sorting ---")
nums_q3 = [10, 20, 30, 20, 40, 20, 50]
print("Count of 20:", nums_q3.count(20))
print("Index of 30:", nums_q3.index(30))

nums_q3.remove(20)       # Removes first occurrence of 20
print("After removing 20:", nums_q3)

nums_q3.sort()           # Sorts in ascending order
print("Sorted List:", nums_q3)


print("\n--- Q4: Reversing a List (2 Ways) ---")
nums_q4 = [1, 2, 3, 4, 5, 6]
print("Reversed using Slicing (Temporary):", nums_q4[::-1])

nums_q4.reverse()        # Reverses original list permanently
print("Reversed using reverse() method:", nums_q4)


print("\n--- Q5: Dynamic List Input & Min/Max ---")
user_numbers = []
for i in range(5):
    num = int(input(f"Enter number {i + 1}: "))
    user_numbers.append(num)

print("Your Final List:", user_numbers)
print("Maximum Number:", max(user_numbers))
print("Minimum Number:", min(user_numbers))
