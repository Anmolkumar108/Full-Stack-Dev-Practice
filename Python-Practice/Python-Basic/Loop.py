"""
===============================================================================
PYTHON NOTES: LOOPS, LOOP CONTROL, MUTABILITY & TUPLES
Author: Your Name
Usage:  Run this file in VS Code to see working examples (no errors).
===============================================================================

1. WHAT IS A LOOP?
   A loop repeats a block of code until a condition is met or a sequence ends.
   Instead of writing print("Sonu") 5 times, a loop handles it cleanly.

   Types of loops in Python:
   - for loop   : Best when iterating over a sequence (range, list, tuple, str).
   - while loop : Best when repeating until a condition becomes False.

2. range(start, stop, step) NOTES
   - Default start : 0
   - stop          : ALWAYS excluded (stops at stop - 1)
   - Default step  : 1
   - Fix from draft: step=2 adds 2 each time (0, 2, 4, ...), NOT (step - 1).

3. LOOP CONTROL
   - break    : Exits the loop immediately when a condition is True.
   - continue : Skips the current iteration and moves to the next one.

4. MUTABLE VS IMMUTABLE
   - Mutable   : Can be changed in place (e.g., list, dict, set).
   - Immutable : Cannot be changed in place (e.g., tuple, str, int).

5. TUPLE METHODS
   - count(value)              : Number of times value appears.
   - index(value, start, stop) : First index of value (raises ValueError if missing).
"""

# ---------------------------------------------------------------------------
# SECTION 1: BASIC for LOOP & range()
# ---------------------------------------------------------------------------
print("--- 1. Repeat text with for loop ---")
for _ in range(5):
    print("Sonu")

print("\n--- 2. range(7) -> 0 to 6 ---")
for i in range(7):
    print(i, end=" ")
print()

print("\n--- 3. range(0, 7, 1) -> start=0, stop=7 (excluded), step=1 ---")
for i in range(0, 7, 1):
    print(i, end=" ")
print()

print("\n--- 4. range(0, 19, 2) -> even numbers up to 18 (step is +2) ---")
for i in range(0, 19, 2):
    print(i, end=" ")
print()

print("\n--- 5. range(4, 41, 4) -> multiples of 4 up to 40 ---")
for i in range(4, 41, 4):
    print(i, end=" ")
print()

# ---------------------------------------------------------------------------
# SECTION 2: LOOPING OVER LIST & STRING
# ---------------------------------------------------------------------------
print("\n--- 6. Loop over a list ---")
my_list = [22, 34, 55, 66, 77, 88]
for item in my_list:
    print(item)

print("\n--- 7. Loop over a string ---")
my_string = "Himanshu"
for ch in my_string:
    print(ch)

# ---------------------------------------------------------------------------
# SECTION 3: MULTIPLICATION TABLE USING for LOOP
# ---------------------------------------------------------------------------
print("\n--- 8. Table of 5 ---")
table_of = 5
for i in range(1, 11):
    print(f"{table_of} x {i} = {table_of * i}")

# ---------------------------------------------------------------------------
# SECTION 4: while LOOP EXAMPLE
# ---------------------------------------------------------------------------
print("\n--- 9. while loop countdown ---")
count = 3
while count > 0:
    print(f"Count: {count}")
    count -= 1

# ---------------------------------------------------------------------------
# SECTION 5: break AND continue
# ---------------------------------------------------------------------------
print("\n--- 10. break example (stops at 4) ---")
for i in range(6):
    if i == 4:
        break
    print(i)

print("\n--- 11. continue example (skips 5) ---")
for i in range(10):
    if i == 5:
        continue
    print(i, end=" ")
print()

# ---------------------------------------------------------------------------
# SECTION 6: TUPLE METHODS
# ---------------------------------------------------------------------------
print("\n--- 12. Tuple methods ---")
scores = (10, 20, 30, 20, 40, 20)
print("Tuple:", scores)
print("Count of 20:", scores.count(20))
print("First index of 30:", scores.index(30))

# ---------------------------------------------------------------------------
# SECTION 7: USER INPUT + LIST + LOOP (MENU / ACTION BY INPUT)
# ---------------------------------------------------------------------------
def run_interactive_list_demo() -> None:
    """Takes items from the user and runs an action based on their choice."""
    items: list[str] = []

    raw_count = input("\nHow many items do you want to add? (0 to skip): ").strip()
    if not raw_count.isdigit():
        print("Skipping interactive demo (enter a number next time).")
        return

    total = int(raw_count)
    for i in range(total):
        value = input(f"Enter item {i + 1}: ").strip()
        items.append(value)

    print("Your list:", items)
    action = input("Choose action ('upper', 'reverse', 'count'): ").strip().lower()

    if action == "upper":
        updated = [item.upper() for item in items]
        print("Uppercase:", updated)
    elif action == "reverse":
        print("Reversed:", list(reversed(items)))
    elif action == "count":
        target = input("Which item do you want to count? ").strip()
        matches = 0
        for item in items:
            if item == target:
                matches += 1
        print(f"'{target}' appeared {matches} time(s).")
    else:
        print("Unknown action; showing items with a loop:")
        for idx, item in enumerate(items, start=1):
            print(f"{idx}. {item}")


if __name__ == "__main__":
    enable_input = input("\nRun interactive user-input list demo? (y/N): ").strip().lower()
    if enable_input == "y":
        run_interactive_list_demo()
