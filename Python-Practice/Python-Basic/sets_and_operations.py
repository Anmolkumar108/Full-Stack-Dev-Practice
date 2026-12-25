"""
===============================================================================
🚀 PYTHON MASTERCLASS NOTES: SETS & SET OPERATIONS (BLOG-STYLE GUIDE)
===============================================================================
Author  : Anmol Kumar
Topic   : Set Basics, Set Methods, Union, Intersection, Difference
===============================================================================

📖 1. WHAT IS A SET?
   - A set is an unordered, mutable collection of UNIQUE elements enclosed in `{}`.
   - Duplicate values are automatically removed.
   - Because sets are unordered, indexing (`my_set[0]`) is NOT allowed.

   ⚠️ Pro Tip (Empty Set Trap):
      `empty = {}`    -> Creates an empty `dict` (Dictionary), NOT a set!
      `empty = set()` -> Creates an empty `set`.

-------------------------------------------------------------------------------
📖 2. SET MODIFICATION METHODS
   - `add(x)`     -> Adds a single item `x` to the set.
   - `update(it)` -> Adds multiple items from a list/tuple/set.
   - `remove(x)`  -> Removes `x`; raises `KeyError` if `x` does NOT exist.
   - `discard(x)` -> Removes `x`; does NOT raise an error if `x` is missing.
   - `pop()`      -> Removes and returns an arbitrary (random) element.
   - `clear()`    -> Removes all elements from the set.

-------------------------------------------------------------------------------
📖 3. MATHEMATICAL SET OPERATIONS
   - `union()` (`|`)                -> All unique elements from both sets.
   - `intersection()` (`&`)         -> Only common elements in both sets.
   - `difference()` (`-`)           -> Elements in Set A, NOT in Set B.
   - `symmetric_difference()` (`^`) -> Elements in either set, NOT in both.
===============================================================================
"""


def section_header(title: str) -> None:
    """Prints a clean, blog-style banner for each section."""
    print(f"\n{'=' * 65}")
    print(f"📌 {title}")
    print(f"{'=' * 65}")


# =============================================================================
# SECTION 1: SET BASICS & AUTOMATIC DUPLICATE REMOVAL
# =============================================================================
section_header("SECTION 1: Set Basics & Duplicate Removal")

raw_numbers = {11, 22, 33, 22, 44, 11, 55}
print("1. Duplicates auto-removed:", raw_numbers)

# Empty set vs empty dict
empty_dict = {}
empty_set = set()
print(f"2. {{}} type    : {type(empty_dict)}")
print(f"3. set() type : {type(empty_set)}")


# =============================================================================
# SECTION 2: SET METHODS (add, update, remove, discard, pop, clear)
# =============================================================================
section_header("SECTION 2: Set Methods in Action")

my_set = {11, 22, 33, 44, 55}
print("Initial Set         :", my_set)

# 1. add() -> Add a single element
my_set.add(66)
print("After add(66)       :", my_set)

# 2. update() -> Add multiple elements at once
my_set.update([77, 88])
print("After update([77,88]):", my_set)

# 3. remove() -> Removes item (throws KeyError if missing)
my_set.remove(66)
print("After remove(66)    :", my_set)

# 4. discard() -> Safe remove (NO error even if 999 is not in set)
my_set.discard(11)
my_set.discard(999)
print("After discard(11 & 999):", my_set)

# 5. pop() -> Removes a random element
removed_item = my_set.pop()
print(f"After pop() [removed {removed_item}]:", my_set)

# 6. clear() -> Empties the set
temp_set = my_set.copy()
temp_set.clear()
print("After clear()       :", temp_set)


# =============================================================================
# SECTION 3: MATHEMATICAL SET OPERATIONS
# =============================================================================
section_header("SECTION 3: Mathematical Set Operations")

x = {11, 22, 33, 44}
y = {33, 44, 77, 88}

print("Set X:", x)
print("Set Y:", y)

# 1. Union (All unique items)
print("\n1. Union (X | Y)                :", x.union(y))

# 2. Intersection (Common items only)
print("2. Intersection (X & Y)         :", x.intersection(y))

# 3. Difference (In X but not in Y)
print("3. Difference (X - Y)           :", x.difference(y))

# 4. Symmetric Difference (Non-common items)
print("4. Symmetric Difference (X ^ Y) :", x.symmetric_difference(y))


# =============================================================================
# SECTION 4: REAL-WORLD USE CASE (REMOVING DUPLICATES FROM A LIST)
# =============================================================================
section_header("SECTION 4: Real-World Use Case")

attendees = ["Anmol", "Sonu", "Anurag", "Sonu", "Himanshu", "Anmol"]
unique_attendees = list(set(attendees))
print("Original List :", attendees)
print("Unique Names  :", unique_attendees)


if __name__ == "__main__":
    print("\n✅ Set & Set Operations notes executed successfully without errors!")
