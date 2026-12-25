"""
===============================================================================
🚀 PYTHON MASTERCLASS NOTES: MUTABILITY & TUPLES (BLOG-STYLE GUIDE)
===============================================================================
Author  : Anmol Kumar
Topic   : Mutable vs Immutable, Tuples, Indexing, Slicing, Unpacking, Methods
===============================================================================

📖 1. MUTABLE VS IMMUTABLE IN PYTHON
   - Mutable (Changeable):
     Objects whose values can be added, updated, or removed in-place without
     changing their memory address (`id()`).
     Examples: `list`, `dict`, `set`

   - Immutable (Unchangeable):
     Objects whose values CANNOT be modified once created. Any "change" creates
     a brand-new object in memory.
     Examples: `tuple`, `str`, `int`, `float`, `bool`

-------------------------------------------------------------------------------
📖 2. WHAT IS A TUPLE?
   - A tuple is an ordered, immutable collection of items enclosed in `()`.
   - Like lists, tuples can store mixed data types (str, int, float, bool).
   - Faster than lists and safe for fixed data (coordinates, RGB colors, config).

   ⚠️ Pro Tip (Single-Item Tuple Trap):
      `t = (10)`  -> This is an `int`, NOT a tuple!
      `t = (10,)` -> Trailing comma makes it a `tuple`.

-------------------------------------------------------------------------------
📖 3. TUPLE METHODS (ONLY 2 BUILT-IN METHODS)
   1. `count(value)`              -> Returns how many times `value` appears.
   2. `index(value, start, stop)` -> Returns the first index of `value`.
                                     (Raises `ValueError` if item is missing).
===============================================================================
"""


def section_header(title: str) -> None:
    """Prints a clean, blog-style banner for each section."""
    print(f"\n{'=' * 65}")
    print(f"📌 {title}")
    print(f"{'=' * 65}")


# =============================================================================
# SECTION 1: MUTABLE VS IMMUTABLE (WITH MEMORY PROOF)
# =============================================================================
section_header("SECTION 1: Mutable vs Immutable Proof")

# 1. Mutable Example (List)
fruits = ["Apple", "Banana"]
print("1. Mutable (List):")
print(f"   Before -> {fruits} | Memory ID: {id(fruits)}")
fruits.append("Mango")
fruits[0] = "Orange"
print(f"   After  -> {fruits} | Memory ID: {id(fruits)} (Same ID!)")

# 2. Immutable Example (Tuple & String)
print("\n2. Immutable (Tuple):")
colors = ("Red", "Green", "Blue")
print(f"   Tuple  -> {colors} | Memory ID: {id(colors)}")
# colors[0] = "Yellow"  # ❌ TypeError: 'tuple' object does not support item assignment
print("   Note: Direct modification like `colors[0] = 'Yellow'` causes TypeError.")


# =============================================================================
# SECTION 2: CREATING TUPLES & INDEXING / SLICING
# =============================================================================
section_header("SECTION 2: Tuple Creation, Indexing & Slicing")

my_tuple = ("Sonu", "Anurag", 10, 20.5)
print("Mixed Tuple:", my_tuple)
print("Type:", type(my_tuple))

# Single-element tuple check
not_a_tuple = (50)
real_tuple = (50,)
print(f"\n(50) type  : {type(not_a_tuple)}")
print(f"(50,) type : {type(real_tuple)}")

# Indexing & Slicing
print("\nIndexing & Slicing:")
print("First item [0]  :", my_tuple[0])
print("Last item [-1]  :", my_tuple[-1])
print("Slice [1:3]     :", my_tuple[1:3])


# =============================================================================
# SECTION 3: TUPLE METHODS -> count() & index()
# =============================================================================
section_header("SECTION 3: Tuple Methods (count & index)")

scores = (10, 20, 30, 10, 40, 10, 50)
print("Scores Tuple:", scores)

print("1. count(10) ->", scores.count(10))
print("2. index(30) ->", scores.index(30))
print("3. index(10, 2) (search starting from index 2) ->", scores.index(10, 2))

# Safe lookup before using .index() to avoid ValueError
target = 99
if target in scores:
    print(f"Index of {target}: {scores.index(target)}")
else:
    print(f"Safe Check: {target} is not in tuple (avoids ValueError).")


# =============================================================================
# SECTION 4: BONUS CONCEPTS (PACKING, UNPACKING & UPDATING WORKAROUND)
# =============================================================================
section_header("SECTION 4: Bonus Concepts (Unpacking & Workaround)")

# 1. Tuple Packing & Unpacking
student = ("Anmol", "BCA", 2026)  # Packing
name, course, year = student       # Unpacking
print(f"1. Unpacked -> Name: {name}, Course: {course}, Year: {year}")

# 2. How to modify a Tuple indirectly (Tuple -> List -> Tuple)
tech_tuple = ("HTML", "CSS", "JS")
temp_list = list(tech_tuple)
temp_list.append("Python")
tech_tuple = tuple(temp_list)
print("2. Updated Tuple via List conversion:", tech_tuple)


if __name__ == "__main__":
    print("\n✅ Mutability & Tuple notes executed successfully without errors!")