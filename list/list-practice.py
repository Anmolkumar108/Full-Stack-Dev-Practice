def display_marks(marks):
    if not marks:
        print("The list is empty!")
    else:
        print("All Student Marks:", marks)

def find_highest(marks):
    if not marks:
        print("The list is empty!")
        return
    highest = marks[0]
    for m in marks:
        if m > highest:
            highest = m
    print("Highest Marks:", highest)

def find_lowest(marks):
    if not marks:
        print("The list is empty!")
        return
    lowest = marks[0]
    for m in marks:
        if m < lowest:
            lowest = m
    print("Lowest Marks:", lowest)

def calculate_average(marks):
    if not marks:
        print("The list is empty!")
        return
    total = 0
    count = 0
    for m in marks:
        total += m
        count += 1
    avg = total / count
    print(f"Average Marks: {avg:.2f}")

def count_passed(marks):
    passed = 0
    for m in marks:
        if m >= 33:
            passed += 1
    print("Total Passed Students (Marks >= 33):", passed)

def count_failed(marks):
    failed = 0
    for m in marks:
        if m < 33:
            failed += 1
    print("Total Failed Students (Marks < 33):", failed)

def search_marks(marks):
    target = int(input("Enter the marks to search: "))
    if target in marks:
        print(f"Yes, {target} is available in the list.")
    else:
        print(f"No, {target} is not in the list.")

def sort_marks(marks):
    asc = sorted(marks)
    desc = sorted(marks, reverse=True)
    print("Ascending Order:", asc)
    print("Descending Order:", desc)

def add_marks(marks):
    new_mark = int(input("Enter new marks to add: "))
    marks.append(new_mark)
    print(f"{new_mark} has been added to the list.")

def remove_marks(marks):
    rem_mark = int(input("Enter the marks to remove: "))
    if rem_mark in marks:
        marks.remove(rem_mark)
        print(f"{rem_mark} has been removed from the list.")
    else:
        print(f"{rem_mark} was not found in the list.")

# Main Program
def main():
    marks = [78, 45, 89, 32, 95, 67, 54, 88]
    
    while True:
        print("\n========== STUDENT MARKS MANAGEMENT ==========")
        print("1. Display All Marks")
        print("2. Highest Marks")
        print("3. Lowest Marks")
        print("4. Average Marks")
        print("5. Passed Students")
        print("6. Failed Students")
        print("7. Search Marks")
        print("8. Sort Marks")
        print("9. Add Marks")
        print("10. Remove Marks")
        print("11. Exit")
        
        choice = input("Enter Your Choice (1-11): ")
        
        if choice == '1':
            display_marks(marks)
        elif choice == '2':
            find_highest(marks)
        elif choice == '3':
            find_lowest(marks)
        elif choice == '4':
            calculate_average(marks)
        elif choice == '5':
            count_passed(marks)
        elif choice == '6':
            count_failed(marks)
        elif choice == '7':
            search_marks(marks)
        elif choice == '8':
            sort_marks(marks)
        elif choice == '9':
            add_marks(marks)
        elif choice == '10':
            remove_marks(marks)
        elif choice == '11':
            print("Exiting the program. Thank you!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 11.")

if __name__ == "__main__":
    main()
