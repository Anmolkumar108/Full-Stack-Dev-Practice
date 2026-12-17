"""
================================================================================
📘 PYTHON PROGRAMMING NOTES: COMPLETE GUIDE TO STRINGS
================================================================================
Author      : Anmol Singh
================================================================================
"""

# ==============================================================================
# 1. WHAT IS A STRING IN PYTHON?
# ==============================================================================
# A String is a sequence of characters (letters, numbers, symbols, or spaces).
# In Python, strings are enclosed inside quotation marks:
#   1. Single Quotes (' ')  -> Best for simple, single-line text.
#   2. Double Quotes (" ")  -> Useful when the text contains a single quote.
#   3. Triple Quotes (''' ''' or """ """) -> Used for multi-line text or using
#      both single and double quotes inside the same string.

name = "Tridev"
single_quote = 'My name is Tridev Sharma'
double_quote = "My name is 'Tridev Sharma'"
triple_quote = '''My name is 'Tridev Sharma'
and I am from "Delhi"'''

print("--- 1. STRING QUOTATIONS ---")
print(single_quote)
print(double_quote)
print(triple_quote)
print()


# ==============================================================================
# 2. STRING IMMUTABILITY (IMPORTANT CONCEPT)
# ==============================================================================
# Strings in Python are IMMUTABLE.
# This means once a string is created, you CANNOT change its individual
# characters directly. You have to create a new string instead.

word = "Python"
# word[0] = "J"  # ❌ This will raise a TypeError!
new_word = "J" + word[1:]  # ✅ Correct way: Create a new string -> "Jython"


# ==============================================================================
# 3. STRING INDEXING
# ==============================================================================
# Indexing allows you to access a single character using its position (index).
#
# Visual Guide for "Human_Body":
#   Characters :  H   u   m   a   n   _   B   o   d   y
#   Positive   :  0   1   2   3   4   5   6   7   8   9   (Left to Right)
#   Negative   : -10 -9  -8  -7  -6  -5  -4  -3  -2  -1   (Right to Left)

drum = "Human_Body"

print("--- 2. STRING INDEXING ---")
print("Original String :", drum)
print("Index [2]       :", drum[2])    # Output: m
print("Index [9]       :", drum[9])    # Output: y
print("Index [-5]      :", drum[-5])   # Output: _ (5th character from the end)
print()


# ==============================================================================
# 4. STRING SLICING
# ==============================================================================
# Slicing extracts a portion (substring) of a string.
#
# Rule of Thumb:
#   - Starting index is INCLUDED.
#   - Ending index is EXCLUDED (stops 1 step before the ending index).
#   - Default start = 0 | Default end = end of string | Default step = 1

# --- A. Two-Parameter Slicing: string[start : end] ---
text1 = "Anmol Marriage With Anurag"

print("--- 3A. TWO-PARAMETER SLICING ---")
print("Full String :", text1)
print("text1[:5]   :", text1[:5])    # Index 0 to 4 -> "Anmol"
print("text1[6:]   :", text1[6:])    # Index 6 to end -> "Marriage With Anurag"
print("text1[:]    :", text1[:])     # Full copy of the string
print()

# --- B. Three-Parameter Slicing: string[start : end : step] ---
# 'step' decides how many characters to jump forward.
text2 = "Alok Weddings With Sonu And Chirantan Wedding With Anmol"

print("--- 3B. THREE-PARAMETER SLICING ---")
print("text2[2::2]   :", text2[2::2])    # Starts at index 2, jumps every 2nd char
print("text2[::2]    :", text2[::2])     # Prints every 2nd character from start
print("text2[5:44:]  :", text2[5:44:])   # Index 5 to 43 with default step 1
print("Reverse String:", text1[::-1])    # Pro Tip: Reverses the entire string!
print()


# ==============================================================================
# 5. STRING OPERATIONS & FORMATTING (BONUS CONCEPTS)
# ==============================================================================
# 1. Concatenation (+): Joins two or more strings together.
# 2. Repetition (*): Repeats a string multiple times.
# 3. f-Strings (Formatted Strings): The cleanest way to insert variables.

first_name = "Anmol"
last_name = "Singh"
age = 19

print("--- 4. STRING FORMATTING & OPERATIONS ---")
print("Full Name :", first_name + " " + last_name)          # Concatenation
print("Separator :", "-" * 20)                              # Repetition
print(f"Bio       : Hello, I am {first_name} and I am {age} years old.")  # f-String
print()


# ==============================================================================
# 6. BUILT-IN STRING METHODS
# ==============================================================================
# Python provides built-in methods to transform, clean, and search strings.
# Note: Since strings are immutable, these methods return a NEW string.

sample = "Anurag I Am Going to call your Brother. Is It Ok?"
spaced_sample = "   Anurag I Am Going to call your Brother. Is It Ok?   "

print("--- 5. STRING METHODS ---")

# 1. Case Conversion Methods
print("upper()      :", sample.upper())        # ALL UPPERCASE
print("lower()      :", sample.lower())        # all lowercase
print("capitalize() :", sample.capitalize())   # Only first letter uppercase
print("title()      :", sample.title())        # First Letter Of Every Word Uppercase

# 2. Cleaning & Replacing Methods
print("strip()      :", spaced_sample.strip()) # Removes extra spaces from start & end
print("replace()    :", sample.replace("Brother", "Sister"))  # Replaces words

# 3. Searching & Counting Methods
print("find('I')    :", sample.find("I"))      # Returns index of first match (-1 if not found)
print("index('I')   :", sample.index("I"))     # Same as find(), but gives Error if not found
print("count('n')   :", sample.count("n"))     # Counts how many times 'n' appears

# 4. Splitting & Joining Methods
words_list = sample.split()                    # Breaks string into a List of words
print("split()      :", words_list)
print("join()       :", "-".join(["Python", "Is", "Awesome"]))  # Joins list into a string

# 5. Checking Start & End (Returns True or False)
print("startswith() :", sample.startswith("Anurag"))  # True
print("startswith() :", sample.startswith("Tridev"))  # False
print("endswith()   :", sample.endswith("Ok?"))       # True
print("endswith()   :", sample.endswith("Tridev"))    # False
