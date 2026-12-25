"""
===============================================================================
🚀 PYTHON MASTERCLASS NOTES: LOOPS & ITERATION (BLOG-STYLE GUIDE)
===============================================================================
Author  : Anmol Kumar
Topic   : for loop, while loop, range(), break, continue, pass, else, nested 
===============================================================================

📖 1. WHAT IS A LOOP?
   A loop is a control structure used to repeat a block of code multiple times
   without writing the same lines again and again.

   ❌ Without Loop:
      print("Anmol")
      print("Anmol")
      print("Anmol")

   ✅ With Loop:
      for _ in range(3):
          print("Anmol")

   Types of Loops in Python:
   1. `for` loop   -> Used when you know how many times to repeat or when
                      iterating over a sequence (list, tuple, string, range).
   2. `while` loop -> Used when you want to repeat a block AS LONG AS a
                      specific condition remains True.

-------------------------------------------------------------------------------
📖 2. UNDERSTANDING range(start, stop, step)
   - `start` : Starting number (Default = 0)
   - `stop`  : Ending number   (ALWAYS excluded; loop stops at `stop - 1`)
   - `step`  : Increment/gap   (Default = 1; e.g., step=2 jumps by +2)

   Examples:
   - range(5)         -> 0, 1, 2, 3, 4
   - range(2, 6)      -> 2, 3, 4, 5
   - range(0, 10, 2)  -> 0, 2, 4, 6, 8
   - range(5, 0, -1)  -> 5, 4, 3, 2, 1  (Reverse counting)

-------------------------------------------------------------------------------
📖 3. LOOP CONTROL STATEMENTS
   - `break`    -> Immediately stops and exits the loop when a condition is met.
   - `continue` -> Skips the current iteration and jumps to the next one.
   - `pass`     -> Does nothing (used as a placeholder for future code).

-------------------------------------------------------------------------------
📖 4. BONUS PRO CONCEPTS (ADDED FOR COMPLETE MASTERY)
   - `enumerate()` -> Gives both index and value while looping over a sequence.
   - `loop + else` -> Runs ONLY if the loop finishes normally (without `break`).
   - `Nested Loop` -> A loop inside another loop (useful for patterns & grids).
===============================================================================
"""


def section_header(title: str) -> None:
    """Prints a clean, blog-style banner for each section."""
    print(f"\n{'=' * 65}")
    print(f"📌 {title}")
    print(f"{'=' * 65}")


# =============================================================================
# SECTION 1: BASIC for LOOP & range() VARIATIONS
# =============================================================================
section_header("SECTION 1: Basic for Loop & range()")

print("1. Repeat a task 5 times:")
for _ in range(5):
    print("Sonu", end=" ")
print()

print("\n2. range(7) -> Default start=0, stop=7 (excluded), step=1:")
for i in range(7):
    print(i, end=" ")
print()

print("\n3. range(0, 7, 1) -> Explicit start, stop, step:")
for i in range(0, 7, 1):
    print(i, end=" ")
print()

print("\n4. range(0, 19, 2) -> Even numbers up to 18 (step = +2):")
for i in range(0, 19, 2):
    print(i, end=" ")
print()

print("\n5. range(4, 41, 4) -> Table / multiples of 4:")
for i in range(4, 41, 4):
    print(i, end=" ")
print()

print("\n6. range(10, 0, -2) -> Reverse loop with negative step:")
for i in range(10, 0, -2):
    print(i, end=" ")
print()


# =============================================================================
# SECTION 2: LOOPING OVER SEQUENCES (LIST, TUPLE, STRING) & enumerate()
# =============================================================================
section_header("SECTION 2: Looping Over List, Tuple, String & enumerate()")

my_list = [22, 34, 55, 66, 77, 88]
print("1. Iterating over a List:")
for num in my_list:
    print(num, end=" ")
print()

my_tuple = ("Python", "FastAPI", "GitHub")
print("\n2. Iterating over a Tuple:")
for tech in my_tuple:
    print(f"- {tech}")

my_string = "Himanshu"
print("\n3. Iterating over a String:")
for ch in my_string:
    print(ch, end=" ")
print()

print("\n4. Using enumerate() to get Index + Value:")
for index, value in enumerate(my_tuple, start=1):
    print(f"Step {index}: {value}")


# =============================================================================
# SECTION 3: MULTIPLICATION TABLE GENERATOR (for LOOP)
# =============================================================================
section_header("SECTION 3: Multiplication Table Using for Loop")

table_of = 5
for i in range(1, 11):
    print(f"{table_of} x {i:2} = {table_of * i}")


# =============================================================================
# SECTION 4: while LOOP (CONDITION-BASED ITERATION)
# =============================================================================
section_header("SECTION 4: while Loop Examples")

# Example A: Incrementing counter (from your notes)
print("1. Incrementing while loop:")
num = 7
step_count = 0
while num <= 10:
    print(f"num = {num} | iteration = {step_count}")
    step_count += 1
    num += 1
print("Loop ended cleanly!")

# Example B: Countdown timer
print("\n2. Countdown while loop:")
timer = 3
while timer > 0:
    print(f"Launching in {timer}...")
    timer -= 1
print("Blast off! 🚀")


# =============================================================================
# SECTION 5: LOOP CONTROL (break, continue, pass)
# =============================================================================
section_header("SECTION 5: Loop Control (break, continue, pass)")

print("1. break -> Stops the loop completely when i == 4:")
for i in range(6):
    if i == 4:
        break
    print(i, end=" ")
print()

print("\n2. continue -> Skips i == 5 and continues to the rest:")
for i in range(10):
    if i == 5:
        continue
    print(i, end=" ")
print()

print("\n3. pass -> Empty placeholder (does nothing):")
for i in range(3):
    if i == 1:
        pass  # Future logic can be written here later
    print(f"Processed {i}")


# =============================================================================
# SECTION 6: BONUS CONCEPTS (for-else & NESTED LOOPS)
# =============================================================================
section_header("SECTION 6: Bonus Concepts (for-else & Nested Loops)")

# 1. for-else: `else` executes ONLY if `break` was NOT triggered
print("1. Searching with for-else:")
numbers = [10, 20, 30, 40]
target = 25
for n in numbers:
    if n == target:
        print(f"Found {target}!")
        break
else:
    print(f"{target} not found in the list.")

# 2. Nested Loop: A loop inside another loop
print("\n2. Nested Loop (Star Pattern):")
for row in range(1, 5):
    for col in range(row):
        print("*", end=" ")
    print()


# =============================================================================
# SECTION 7: INTERACTIVE PRACTICE (USER INPUT + LIST + LOOP)
# =============================================================================
def run_interactive_list_demo() -> None:
    """Takes user input into a list and performs operations using loops."""
    section_header("SECTION 7: Interactive User Input + List + Loop")

    raw_count = input("How many items do you want to add? ").strip()
    if not raw_count.isdigit():
        print("Invalid number entered. Exiting interactive demo.")
        return

    items: list[str] = []
    for i in range(int(raw_count)):
        val = input(f"Enter item {i + 1}: ").strip()
        items.append(val)

    print("\nYour List:", items)
    print("Available actions: [1] Uppercase  [2] Reverse  [3] Count Item")
    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "1":
        for item in items:
            print(item.upper())
    elif choice == "2":
        for i in range(len(items) - 1, -1, -1):
            print(items[i])
    elif choice == "3":
        search_item = input("Enter item to count: ").strip()
        count = 0
        for item in items:
            if item == search_item:
                count += 1
        print(f"'{search_item}' appears {count} time(s).")
    else:
        print("Invalid choice. Printing list normally:")
        for idx, item in enumerate(items, start=1):
            print(f"{idx}. {item}")


# =============================================================================
# ENTRY POINT (SAFE FOR GITHUB & DIRECT EXECUTION)
# =============================================================================
if __name__ == "__main__":
    print("\n✅ All loop examples executed successfully without errors!")
    ask = input("Do you want to run the interactive user-input section? (y/N): ").strip().lower()
    if ask == "y":
        run_interactive_list_demo()
