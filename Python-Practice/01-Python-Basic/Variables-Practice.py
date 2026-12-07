# ======================================================================================
# 📌 WHAT IS A VARIABLE?
# ======================================================================================
# Definition: A variable is like a container used to store data values in memory.
#
# Example:
#   blue_drum = "Water"      # 'blue_drum' is the container, "Water" is the stored value.
#   age = 25                 # 'age' stores the number 25.


# ======================================================================================
# 📏 VARIABLE NAMING RULES
# ======================================================================================
# 1. Must start with a letter (a-z, A-Z) or an underscore (_).
# 2. Cannot start with a number (0-9).
# 3. Can only contain letters, numbers, and underscores (No special symbols like @, $, %).
# 4. Cannot use Python keywords as variable names.
# 5. Variable names are case-sensitive (age, Age, and AGE are three different variables).
#
# Examples:
#   blue_drum = "Valid"      # ✅ Right (Uses letters and underscore)
#   _drum1 = "Valid"         # ✅ Right (Starts with underscore)
#   Blue@Drum = "Invalid"    # ❌ Wrong (Contains '@' symbol)
#   1_blue_drum = "Invalid"  # ❌ Wrong (Starts with a number)


# ======================================================================================
# 🔑 WHAT IS A KEYWORD?
# ======================================================================================
# Definition: Keywords are reserved words in Python that have a special, fixed meaning.
#             You cannot use them as variable names, function names, or identifiers.
#
# There are Total 39 Types of Keywords in python 35 Hard and 5 soft Keywords.

# Examples:
#   if, else, while, for, def, class, True, False, None, import, return
#
#   if = 10                  # ❌ Wrong ('if' is a reserved keyword)


# ======================================================================================
# 📌 Question In Variables?
# ======================================================================================

# Q1. Student Result Calculator ?
# name = input("Enter your name: ")
# sub1 = int(input("Enter marks for subject 1: "))
# sub2 = int(input("Enter marks for subject 2: "))
# sub3 = int(input("Enter marks for subject 3: "))
# sub4 = int(input("Enter marks for subject 4: "))
# total_marks = sub1 + sub2 + sub3 + sub4
# print("====================================")
# print(f"Hello {name}, 👋")
# print(f"Your total marks are: {total_marks}")
# print("====================================")


# Q2. Employee Salary Calculator ?
emp_name = input("Enter employee Name: ")
emp_id = input("Enter employee ID: ")
basic_salary = float(input("Enter basic salary: "))
hra = basic_salary * 0.20
da = basic_salary * 0.15
tax = basic_salary * 0.10

Total_Allowance = hra + da
Gross_Salary = basic_salary + Total_Allowance - tax
Tax_Amount = tax
net_salary = Gross_Salary - Tax_Amount
print("====================================")
print(f"Employee Name: {emp_name}")
print(f"Employee ID: {emp_id}")
print(f"Basic Salary: ₹{basic_salary}")
print(f"HRA: ₹{hra}")
print(f"DA: ₹{da}")
print(f"Tax: ₹{tax}")
print(f"Total Allowance: ₹{Total_Allowance}")
print(f"Net Salary: ₹{net_salary}")
print(f"Gross Salary: ₹{Gross_Salary}")
print("====================================")

