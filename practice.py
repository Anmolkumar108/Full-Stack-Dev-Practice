my_list = []
n = int(input("Enter the number of items: "))
for i in range(n):
    item = input("Enter Iteam: ")
    my_list.append(item)

print("==============================================================")

ops = int(input("How Many Method Do You Want to Perform?: "))

for i in range(ops):
    print("\nAvailable methods: append, remove, pop, sort, reverse, clear")
    choice = input("Enter Method Name: ")

    if choice == "append":
        val = input("Enter iteam to append: ")
        my_list.append(val)

    elif choice == "remove":
        val = input("Enter iteam To Remove: ")
        my_list.remove(val)

    elif choice == "pop":
        if my_list:
            my_list.pop()
        else:
            pass

    elif choice == "sort":
        my_list.sort()

    elif choice == "reverse":
        my_list.reverse()

    elif choice == "clear":
        my_list.clear()
    else:
        print("Invalid method name!")

    print("Updated List:", my_list)

print("==============================================================")