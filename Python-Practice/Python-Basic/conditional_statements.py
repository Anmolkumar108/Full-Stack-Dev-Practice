"""
===============================================================================
🚀 PYTHON MASTERCLASS NOTES: CONDITIONAL STATEMENTS (BLOG-STYLE GUIDE)
===============================================================================
Author  : Anmol Kumar
Topic   : if, if-else, if-elif-else, Nested if, Logical Operators, Ternary
===============================================================================

📖 1. WHAT ARE CONDITIONAL STATEMENTS?
   Conditional statements allow a program to make decisions and execute
   different blocks of code based on whether a condition is `True` or `False`.

   Types of Conditional Statements in Python:
   1. `if`           -> Runs a block ONLY when a single condition is True.
   2. `if-else`      -> Chooses between two paths (True block vs False block).
   3. `if-elif-else` -> Checks multiple conditions in sequence from top to bottom.
   4. `Nested if`    -> An `if` statement inside another `if` statement.

-------------------------------------------------------------------------------
📖 2. LOGICAL OPERATORS USED IN CONDITIONS
   - `and` -> True if BOTH conditions are True.
   - `or`  -> True if AT LEAST ONE condition is True.
   - `not` -> Reverses the boolean result (`True` becomes `False`).
===============================================================================
"""


def section_header(title: str) -> None:
    """Prints a clean, blog-style banner for each section."""
    print(f"\n{'=' * 65}")
    print(f"📌 {title}")
    print(f"{'=' * 65}")


# =============================================================================
# SECTION 1: SIMPLE if STATEMENT
# =============================================================================
section_header("SECTION 1: Simple if Statement")

marks = 78
print(f"Student Marks: {marks}")

if marks >= 70:
    print("Result: Grade A+ (Distinction)")

if 50 < marks < 60:
    print("Result: Grade B")


# =============================================================================
# SECTION 2: if-else STATEMENT (TWO OUTCOMES)
# =============================================================================
section_header("SECTION 2: if-else Statement")

age = 19
print(f"Person Age: {age}")

if age >= 18:
    print("Status: Eligible to vote ✅")
else:
    print("Status: Not eligible to vote ❌")


# =============================================================================
# SECTION 3: if-elif-else STATEMENT (MULTIPLE CONDITIONS)
# =============================================================================
section_header("SECTION 3: if-elif-else Statement")

a = 25
b = 40
print(f"Comparing Numbers: a = {a}, b = {b}")

if a > b:
    print(f"First number ({a}) is bigger.")
elif b > a:
    print(f"Second number ({b}) is bigger.")
else:
    print(f"Both numbers are equal ({a} == {b}).")


# =============================================================================
# SECTION 4: BONUS CONCEPTS (NESTED if, LOGICAL OPERATORS & TERNARY)
# =============================================================================
section_header("SECTION 4: Bonus Concepts (Nested if & Ternary)")

# 1. Nested if (Condition inside another condition)
has_id = True
applicant_age = 21
print("1. Nested if Check:")
if applicant_age >= 18:
    if has_id:
        print("   Entry Allowed: Age verified + Valid ID present.")
    else:
        print("   Entry Denied: Please bring a valid ID.")
else:
    print("   Entry Denied: Underage.")

# 2. Logical Operators (and / or)
attendance = 82
assignment_done = True
print("\n2. Logical Operator Check:")
if attendance >= 75 and assignment_done:
    print("   Eligible for Final Exam!")
else:
    print("   Not eligible for Final Exam.")

# 3. Ternary Operator (Clean 1-line if-else)
number = 14
parity = "Even" if number % 2 == 0 else "Odd"
print(f"\n3. Ternary One-Liner: {number} is {parity}")


# =============================================================================
# SECTION 5: INTERACTIVE GRADE & NUMBER CHECKER
# =============================================================================
def run_interactive_conditionals() -> None:
    """Interactive demo for testing marks and number comparison."""
    section_header("SECTION 5: Interactive Grade Calculator")

    raw_marks = input("Enter your marks (0-100): ").strip()
    if not raw_marks.isdigit():
        print("Please enter a valid numeric mark.")
        return

    score = int(raw_marks)
    if score < 0 or score > 100:
        print("Invalid marks! Must be between 0 and 100.")
    elif score >= 90:
        print("Grade: O (Outstanding)")
    elif score >= 75:
        print("Grade: A+")
    elif score >= 60:
        print("Grade: A")
    elif score >= 50:
        print("Grade: B")
    elif score >= 33:
        print("Grade: C (Pass)")
    else:
        print("Grade: F (Fail)")


if __name__ == "__main__":
    print("\n✅ Conditional Statements notes executed successfully without errors!")
    choice = input("Run interactive grade calculator? (y/N): ").strip().lower()
    if choice == "y":
        run_interactive_conditionals()
