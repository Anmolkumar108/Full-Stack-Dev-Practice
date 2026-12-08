# Q1.
students = ["Anmol", "Divya", "Anirudh", "Anurag", "Prince"]
print("Students List:", students)
print("First Student:", students[0])
print("Last Student:", students[-1])
print("Number of Students:", len(students))

# Q2.
numbers = [10, 20, 30, 40, 50]
print("Original List:", numbers)
numbers[1] = 25
print("Modified List:", numbers)
numbers.append(60)
print("List after appending 60:", numbers)
numbers.insert(0, 5)
print("List after inserting 5 at the beginning:", numbers)


# Q3.
numbers = [10, 20, 30, 20, 40, 20, 50]
print("Count of 20:", numbers.count(20))
print(numbers.index(30))
numbers.remove(20)
print(numbers)
numbers.sort()
print(numbers)

# Q4.
numbers = [1, 2, 3, 4, 5, 6]
print(numbers[::-1])
numbers.reverse()
print(numbers)

# Q5.
numbers = []
for i in range(5):
    num = int(input(f"Enter number {i + 1}: "))
    numbers.append(num)
max_num = max(numbers)
min_num = min(numbers)

print("Your List Number ", numbers)
print("Max number", max_num)
print("Min Number", min_num)


