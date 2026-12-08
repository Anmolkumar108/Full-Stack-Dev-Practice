# ==============================================================================
#                        PYTHON OPERATORS
# ==============================================================================

# ------------------------------------------------------------------------------
# WHAT IS AN OPERATOR?
# ------------------------------------------------------------------------------
# Definition : Symbols or keywords used to perform operations between operands
#              (variables or values) are called operators.
#              (Note: Some operators like `not` or `~` work on a single operand.)
# Examples   : +, -, *, /, %, //, **, =, ==, !=, >, <, >=, <=, and, or, not


# ==============================================================================
# 1. ARITHMETIC OPERATORS (Basic math operations)
# ==============================================================================
# +   -> Addition       : Adds two values together.                 (Eg: 5 + 3  = 8)
# -   -> Subtraction    : Subtracts the second value from the first.(Eg: 5 - 3  = 2)
# *   -> Multiplication : Multiplies two values.                    (Eg: 5 * 3  = 15)
# /   -> Division       : Returns float division (with decimal).    (Eg: 5 / 2  = 2.5)
# %   -> Modulus        : Returns the remainder after division.     (Eg: 5 % 2  = 1)
# //  -> Floor Division : Removes decimal and returns whole integer.(Eg: 5 // 2 = 2)
# **  -> Exponentiation : Calculates power (x raised to power y).   (Eg: 2 ** 3 = 8)


# ==============================================================================
# 2. COMPARISON / RELATIONAL OPERATORS (Compare values and return True/False)
# ==============================================================================
# ==  -> Equal to               : Are both values equal?            (Eg: 5 == 5  -> True)
# !=  -> Not equal to           : Are both values different?        (Eg: 5 != 3  -> True)
# >   -> Greater than           : Is the left value greater?        (Eg: 5 > 3   -> True)
# <   -> Less than              : Is the left value smaller?        (Eg: 5 < 3   -> False)
# >=  -> Greater than or equal  : Greater than or equal to?         (Eg: 5 >= 5  -> True)
# <=  -> Less than or equal     : Less than or equal to?            (Eg: 3 <= 5  -> True)


# ==============================================================================
# 3. LOGICAL OPERATORS (Combine conditions and return True/False)
# ==============================================================================
# and -> Logical AND : Returns True only if both conditions are True, else False.
#                    (Eg: True and False -> False)
# or  -> Logical OR  : Returns True if at least one is True; False if both are False.
#                    (Eg: False or True -> True)
# not -> Logical NOT : Reverses the result (True becomes False, False becomes True).
#                    (Eg: not True -> False)


# ==============================================================================
# 4. ASSIGNMENT OPERATORS (Used to store and update values in variables)
# ==============================================================================
# =   -> Assign         : Assigns the right value to the left variable. (x = 5)
# +=  -> Add & Assign   : x = x + 3  (First add, then assign)
# -=  -> Sub & Assign   : x = x - 3  (First subtract, then assign)
# *=  -> Mul & Assign   : x = x * 3  (First multiply, then assign)
# /=  -> Div & Assign   : x = x / 3  (First float divide, then assign)
# %=  -> Mod & Assign   : x = x % 3  (First take remainder, then assign)
# //= -> Floor & Assign : x = x // 3 (First floor divide, then assign)
# **= -> Exp & Assign   : x = x ** 3 (First calculate power, then assign)


# ==============================================================================
# 5. BITWISE OPERATORS (Convert numbers to binary bits and perform operations)
# ==============================================================================
# &   -> Bitwise AND   : 1 if both bits are 1, else 0.             (Eg: 5 & 3  = 1)
# |   -> Bitwise OR    : 1 if at least one bit is 1, else 0.       (Eg: 5 | 3  = 7)
# ^   -> Bitwise XOR   : 1 if bits are different, 0 if same.       (Eg: 5 ^ 3  = 6)
# ~   -> Bitwise NOT   : Flips every bit (~x = -(x+1)).            (Eg: ~5     = -6)
# <<  -> Left Shift    : Shifts bits to the left (x * 2^n).        (Eg: 5 << 1 = 10)
# >>  -> Right Shift   : Shifts bits to the right (x // 2^n).      (Eg: 5 >> 1 = 2)


# ==============================================================================
# 6. MEMBERSHIP OPERATORS (Check if an item exists inside a sequence)
# ==============================================================================
# in     -> Returns True if value is present in sequence (list, string, tuple, set, dict keys).
#           (Eg: "a" in "cat" -> True)
# not in -> Returns True if value is NOT present in sequence.
#           (Eg: "z" not in "cat" -> True)


# ==============================================================================
# 7. IDENTITY OPERATORS (Check memory location / same object, not just value)
# ==============================================================================
# is     -> Returns True if both variables point to the exact same object in memory.
#           (Eg: a is b -> True if same memory address)
# is not -> Returns True if both variables point to different objects in memory.
#           (Eg: a is not b -> True if different memory address)



# ======================================================================================
# 📌 Practice Operators?
# ======================================================================================
# 1. Calculator ?
# num1 = int(input("Enter First Number : "))
# num2 = int(input("Enter Second Number : "))
# print("Addition : ", num1 + num2)
# print("Subtraction : ", num1 - num2)
# print("Multiplication : ", num1 * num2)
# print("Division : ", num1 / num2)
# print("Modulus : ", num1 % num2)
# print("Floor Division : ", num1 // num2)
# print("Exponentiation : ", num1 ** num2)

# 2. Even or Odd Checker ?
# num = int(input("Enter a Number : "))
# if num % 2 == 0:
#     print(num, "is Even")
# else: 
#     print(num, "is Odd")

# 3.Loan Eligibility Checker ?
age = int(input("Enter Your Age : "))
monthly_income = int(input("Enter Your Monthly Income : "))
Existing_loan = input("Do you have any existing loan? (yes/no) : ").strip().lower()

if age >= 21 and monthly_income >= 25000 and Existing_loan in ("no", "n"):
    print("You are eligible for the loan.")
else:
    print("You are not eligible for the loan.")
    if age < 21:
            print("Reason: You must be at least 21 years old.")
    if monthly_income < 25000:
            print("Reason: Your monthly income must be at least 25,000.")
    if Existing_loan in ("yes", "y"):
            print("Reason: You have an existing loan.")