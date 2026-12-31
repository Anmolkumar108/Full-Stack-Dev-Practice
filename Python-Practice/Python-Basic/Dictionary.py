# ============================================================
# Python Data Structures
# Topic: Dictionary in Python
# Author: Anmol Kumar
# ============================================================


# ============================================================
# 1. WHAT IS A DICTIONARY?
# ============================================================

# Dictionary is a built-in data structure in Python.
# It is used to store data in Key-Value pairs.

# Key   : Value

# Important Features:
# 1. Dictionary is Mutable (we can add, update and delete data).
# 2. Keys must be unique.
# 3. Values can be duplicated.
# 4. Keys must be hashable (e.g. str, int, tuple).
# 5. Values can be of any data type.
# 6. Dictionary maintains insertion order (Python 3.7+).

# Syntax:
# dictionary_name = {key: value}

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA",
    "mobile": "9999999999"
}

print(student)


# ============================================================
# 2. ACCESSING DICTIONARY ELEMENTS
# ============================================================

# We can access dictionary values using their keys.

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA"
}

# Method 1: Using Square Brackets []

print(student["name"])
print(student["age"])

# If the key does not exist, square brackets raise KeyError.

# Method 2: Using get()

print(student.get("name"))
print(student.get("city"))

# get() returns None if the key does not exist.

# We can also provide a default value.

print(student.get("city", "Not Available"))


# ============================================================
# 3. ADDING AND UPDATING ELEMENTS
# ============================================================

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA"
}

# Adding a new key-value pair.

student["city"] = "Patna"

# Updating an existing value.

student["age"] = 20

print(student)

# Using update() to add or update multiple elements.

student.update({
    "course": "Python Full Stack",
    "grade": "A"
})

print(student)


# ============================================================
# 4. DELETING ELEMENTS
# ============================================================

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA",
    "city": "Patna"
}

# Method 1: pop()
# Removes the specified key and returns its value.

removed_value = student.pop("course")

print("Removed Value:", removed_value)
print(student)


# Method 2: del
# Deletes a particular key-value pair.

del student["age"]

print(student)


# Method 3: popitem()
# Removes and returns the last inserted key-value pair.

removed_item = student.popitem()

print("Removed Item:", removed_item)
print(student)


# Method 4: clear()
# Removes all elements from the dictionary.

student.clear()

print(student)


# ============================================================
# 5. DICTIONARY METHODS
# ============================================================

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA"
}


# keys()
# Returns all keys.

print(student.keys())


# values()
# Returns all values.

print(student.values())


# items()
# Returns all key-value pairs as tuples.

print(student.items())


# get()
# Returns the value of a specified key.

print(student.get("name"))


# update()
# Adds or updates key-value pairs.

student.update({"city": "Patna"})

print(student)


# setdefault()
# Returns the value of a key.
# If the key does not exist, it adds that key with the given value.

student.setdefault("grade", "A")

print(student)


# copy()
# Creates a shallow copy of the dictionary.

student_copy = student.copy()

print(student_copy)


# pop()
# Removes a specified key and returns its value.

student.pop("grade")

print(student)


# popitem()
# Removes the last inserted key-value pair.

student.popitem()

print(student)


# clear()
# Removes all key-value pairs.

student.clear()

print(student)


# ============================================================
# 6. CHECKING KEYS IN A DICTIONARY
# ============================================================

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA"
}

# Using 'in' operator.

print("name" in student)       # True
print("city" in student)       # False

# Using 'not in' operator.

print("city" not in student)   # True

# Note: 'in' checks keys by default, not values.

print("Anmol" in student)      # False


# ============================================================
# 7. LENGTH OF A DICTIONARY
# ============================================================

# len() returns the total number of key-value pairs.

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA"
}

print(len(student))  # 3


# ============================================================
# 8. LOOPING THROUGH A DICTIONARY
# ============================================================

student = {
    "name": "Anmol",
    "age": 19,
    "course": "BCA"
}


# Method 1: Loop through keys.

for key in student:
    print(key)


# Method 2: Loop through values.

for value in student.values():
    print(value)


# Method 3: Loop through key-value pairs.

for key, value in student.items():
    print(key, ":", value)


# ============================================================
# 9. NESTED DICTIONARY
# ============================================================

# A dictionary inside another dictionary is called
# a Nested Dictionary.

students = {

    "ST001": {
        "name": "Anmol",
        "age": 19,
        "course": "BCA"
    },

    "ST002": {
        "name": "Sonu",
        "age": 20,
        "course": "B.Tech"
    },

    "ST003": {
        "name": "Anurag",
        "age": 18,
        "course": "B.Tech"
    }
}

# Accessing nested dictionary values.

print(students["ST001"]["name"])
print(students["ST002"]["course"])

# Updating nested dictionary values.

students["ST001"]["age"] = 20

print(students["ST001"])

# Adding a new student.

students["ST004"] = {
    "name": "Rahul",
    "age": 21,
    "course": "BCA"
}

print(students)


# ============================================================
# 10. DICTIONARY COPY VS ASSIGNMENT
# ============================================================

student = {
    "name": "Anmol",
    "age": 19
}


# Method 1: Assignment (=)

student_copy = student

# Both variables refer to the same dictionary.
# Changes made using one variable are visible through the other.

student_copy["age"] = 20

print(student)
print(student_copy)


# Method 2: copy()

student = {
    "name": "Anmol",
    "age": 19
}

student_copy = student.copy()

# Creates a separate outer dictionary.

student_copy["age"] = 21

print(student)
print(student_copy)

# Important:
# copy() creates a shallow copy.
# Nested mutable objects inside it are still shared.


# ============================================================
# 11. DICTIONARY COMPREHENSION
# ============================================================

# Dictionary comprehension provides a short way
# to create dictionaries.

# Syntax:
# {key_expression: value_expression for item in iterable}

numbers = [1, 2, 3, 4, 5]

squares = {num: num ** 2 for num in numbers}

print(squares)

# Output:
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


# Dictionary comprehension with condition.

even_squares = {
    num: num ** 2
    for num in numbers
    if num % 2 == 0
}

print(even_squares)

# Output:
# {2: 4, 4: 16}


# ============================================================
# 12. CREATING DICTIONARY USING dict()
# ============================================================

# We can also create a dictionary using dict().

student = dict(
    name="Anmol",
    age=19,
    course="BCA"
)

print(student)


# ============================================================
# 13. DICTIONARY FROM KEYS USING fromkeys()
# ============================================================

# fromkeys() creates a dictionary using the given keys
# and assigns the same initial value to every key.

subjects = ["Python", "Java", "C"]

result = dict.fromkeys(subjects, 0)

print(result)

# Output:
# {'Python': 0, 'Java': 0, 'C': 0}


# ============================================================
# 14. DICTIONARY KEYS MUST BE HASHABLE
# ============================================================

# Dictionary keys must be hashable.
# Common examples of valid keys:
# 1. String
# 2. Integer
# 3. Float
# 4. Boolean
# 5. Tuple (if all its elements are hashable)

example = {
    "name": "Anmol",
    101: "Student",
    10.5: "Number",
    (1, 2): "Tuple Key"
}

print(example)

# Lists, sets and dictionaries cannot be used as dictionary keys
# because they are mutable and unhashable.


# ============================================================
# 15. MERGING DICTIONARIES
# ============================================================

# Python 3.9+ supports the | operator to merge dictionaries.

dict1 = {
    "name": "Anmol",
    "age": 19
}

dict2 = {
    "course": "BCA",
    "city": "Patna"
}

result = dict1 | dict2

print(result)

# If both dictionaries contain the same key,
# the value from the right-hand dictionary is used.


# ============================================================
# 16. IMPORTANT DIFFERENCE
# ============================================================

# Dictionary:
# - Stores data in key-value pairs.
# - Keys are unique.
# - Values can be duplicated.
# - Mutable data structure.
# - Created using curly brackets {}.


# ============================================================
# END OF DICTIONARY NOTES
# ============================================================
