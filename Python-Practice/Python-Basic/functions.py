"""
================================================================================
📘 PYTHON FUNCTIONS: COMPLETE GUIDE FROM BASICS TO ADVANCED
================================================================================
Author      : Anmol Kumar
Topic       : Python Functions (Syntax, Arguments, Scope, Lambdas, Decorators)oops_part1_notes.py
================================================================================

📌 OVERVIEW:
Think of a Python function like a Coffee Vending Machine:
  1. Defining (`def`)  -> Building the machine and wiring its internal logic.
  2. Parameters        -> The empty slots waiting for ingredients (milk, coffee).
  3. Arguments         -> The actual ingredients you put into those slots.
  4. Function Body     -> The internal heating and mixing process.
  5. `return`          -> The cup of hot coffee coming out of the tray.
  6. Calling `()`      -> Pressing the "START" button to run it.

================================================================================
"""

# ==============================================================================
# 1. DEFINING & CALLING A FUNCTION (THE "DRY" PRINCIPLE)
# ==============================================================================
# A function is a named, reusable block of code designed to perform one clear
# task. In professional development, we follow the DRY principle:
# "Don't Repeat Yourself." Instead of writing the same 10 lines repeatedly,
# you write them once inside a function and call it whenever needed.
#
# Important Rule: Defining a function does NOT execute it. Python only reads
# and stores the blueprint in memory until you call it using `()`.

print("\n--- 1. DEFINING & CALLING A FUNCTION ---")


def brew_coffee():
    """Prints a simple status message when called."""
    print("☕ Grinding beans... Boiling water... Coffee is ready!")


# Pressing the "START" button (Calling the function)
brew_coffee()
brew_coffee()  # Can be reused as many times as needed


# ==============================================================================
# 2. PARAMETERS VS. ARGUMENTS
# ==============================================================================
# Beginners often confuse these two terms, though the difference is simple:
#   - Parameter : The placeholder variable listed inside `()` when DEFINING.
#   - Argument  : The actual real-world value passed inside `()` when CALLING.

print("\n--- 2. PARAMETERS VS. ARGUMENTS ---")


def greet_developer(name, language):  # `name` and `language` are PARAMETERS
    print(f"👋 Hello {name}! Welcome to {language} development.")


greet_developer("Anmol", "Python")    # `"Anmol"` and `"Python"` are ARGUMENTS
greet_developer("Riya", "FastAPI")


# ==============================================================================
# 3. `print()` VS. `return` (DISPLAYING VS. DELIVERING DATA)
# ==============================================================================
# This is one of the most important concepts in programming:
#   - `print()` only displays text on your terminal screen. It does NOT send
#     any value back to your program (the function implicitly returns `None`).
#     Imagine a shopkeeper showing you a watch behind a glass counter—you can
#     see it, but you cannot take it home or use it.
#   - `return` hands the actual calculated data back to the caller so you can
#     store it in a variable, pass it to another function, or do math with it.
#
# Execution Rule: The moment Python executes a `return` statement, the function
# immediately exits. Any code written below `return` inside that block will
# never run.

print("\n--- 3. PRINT VS. RETURN ---")


def add_using_print(a, b):
    print("Inside print function:", a + b)
    # No `return` statement here, so Python automatically returns `None`


def add_using_return(a, b):
    total = a + b
    return total
    print("This line will NEVER execute because `return` already exited!")


val_from_print = add_using_print(10, 20)
val_from_return = add_using_return(10, 20)

print("Stored value from print() :", val_from_print)   # Output: None
print("Stored value from return():", val_from_return)  # Output: 30

# Because `val_from_return` holds the integer 30, we can reuse it in math:
final_bill = val_from_return + 70
print("Final bill after adding 70:", final_bill)


# ==============================================================================
# 4. RETURNING MULTIPLE VALUES (TUPLE UNPACKING)
# ==============================================================================
# Unlike some languages that only allow returning a single value, Python lets
# you return multiple values separated by commas. Behind the scenes, Python
# packs them into a Tuple and lets you unpack them cleanly into variables.

print("\n--- 4. RETURNING MULTIPLE VALUES ---")


def analyze_numbers(numbers):
    lowest = min(numbers)
    highest = max(numbers)
    average = sum(numbers) / len(numbers)
    return lowest, highest, average  # Packed as a tuple: (lowest, highest, average)


low, high, avg = analyze_numbers([10, 25, 40, 5, 20])
print(f"Min: {low} | Max: {high} | Average: {avg}")


# ==============================================================================
# 5. ALL 5 TYPES OF FUNCTION ARGUMENTS
# ==============================================================================
# Python gives you five flexible ways to pass data into functions depending on
# whether your inputs are fixed, optional, or unlimited in count.

print("\n--- 5. TYPES OF FUNCTION ARGUMENTS ---")


# (A) POSITIONAL ARGUMENTS
# Values are matched strictly by their left-to-right order. Swapping the order
# changes the meaning completely.
def student_info(name, city):
    print(f"Student: {name} | City: {city}")


student_info("Anmol", "Lakhisarai")  # Correct order
student_info("Lakhisarai", "Anmol")  # Wrong order -> Wrong output!


# (B) KEYWORD ARGUMENTS
# By explicitly naming `parameter=value` during the call, order no longer
# matters. This also makes complex function calls much easier to read.
student_info(city="Lakhisarai", name="Anmol")


# (C) DEFAULT ARGUMENTS
# Provides a fallback value if the caller omits that argument.
# Strict Syntax Rule: Default parameters MUST always be placed AFTER all
# non-default (required) parameters.
def order_pizza(size, crust="Thin Crust", topping="Extra Cheese"):
    print(f"🍕 Order: {size} Pizza | Crust: {crust} | Topping: {topping}")


order_pizza("Large")                              # Uses both defaults
order_pizza("Medium", topping="Paneer")           # Overrides only `topping`
order_pizza("Small", "Cheese Burst", "Mushroom")  # Overrides everything


# (D) `*args` (VARIABLE-LENGTH POSITIONAL ARGUMENTS)
# When you don't know ahead of time how many values a user will pass, prefix
# a parameter with `*`. Python collects all extra positional arguments into a
# single TUPLE `()`. (The name `args` is a convention; `*` does the actual work.)
def calculate_cart_total(*prices):
    print(f"Items Tuple: {prices} -> Total Amount: ₹{sum(prices)}")


calculate_cart_total(199, 499)
calculate_cart_total(50, 120, 300, 80, 150)


# (E) `**kwargs` (VARIABLE-LENGTH KEYWORD ARGUMENTS)
# When you want to accept any number of named `key=value` pairs, prefix a
# parameter with `**`. Python collects them into a DICTIONARY `{}`.
def create_user_profile(username, **extra_details):
    print(f"Username: {username} | Details Dict: {extra_details}")


create_user_profile("anmol_dev", role="Backend Developer", city="Bihar", active=True)


# ==============================================================================
# 6. VARIABLE SCOPE & THE LEGB RULE (LOCAL VS. GLOBAL)
# ==============================================================================
# Scope determines WHERE a variable can be seen and modified:
#   - Global Variable : Created outside all functions. Accessible anywhere in
#                       the file (like a public notice board).
#   - Local Variable  : Created inside a function. Exists ONLY while that
#                       function is running and is erased from memory as soon
#                       as the function finishes (like a private scratchpad).
#
# When Python looks up a variable name, it searches in this exact order (LEGB):
#   1. L - Local      (Inside the current function)
#   2. E - Enclosing  (Inside any outer/parent functions)
#   3. G - Global     (At the top level of the module/file)
#   4. B - Built-in   (Python's built-in names like `len`, `sum`, `print`)

print("\n--- 6. VARIABLE SCOPE (LOCAL VS. GLOBAL) ---")

platform_name = "GitHub"  # Global variable


def check_access():
    session_token = "TOKEN_8842"  # Local variable
    print("Inside function -> Global:", platform_name)
    print("Inside function -> Local :", session_token)


check_access()
# print(session_token)  # ❌ NameError: 'session_token' is not defined outside!

# Modifying a Global Variable inside a Function:
# By default, assigning a value inside a function creates a new local variable.
# Use the `global` keyword only when you genuinely need to update a global one.
login_attempts = 0


def record_login():
    global login_attempts
    login_attempts += 1


record_login()
record_login()
print("Total Login Attempts (Global):", login_attempts)


# ==============================================================================
# 7. DOCSTRINGS & TYPE HINTS (PROFESSIONAL CODE STANDARDS)
# ==============================================================================
# Clean code is written for humans to read, not just machines:
#   - Type Hints (`price: float -> float`): Tell editors like VS Code what
#     data types are expected, enabling smart autocomplete and bug warnings.
#   - Docstrings (`"""..."""`): Multi-line documentation placed right under the
#     `def` line. Hovering over the function in VS Code displays this text!

print("\n--- 7. DOCSTRINGS & TYPE HINTS ---")


