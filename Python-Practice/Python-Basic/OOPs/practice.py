class Employee:
    def __init__(self, name="", salary=0, department=""):
        self.name = name
        self.salary = salary
        self.department = department

    def input(self):
        self.name = input("Enter Name: ")
        self.salary = int(input("Enter Salary: "))
        self.department = input("Enter Department: ")

    def show(self):
        print("\n--- Employee Details ---")
        print("Name: ", self.name)
        print("Salary: ", self.salary)
        print("Department", self.department)

print("======== First Employee Detail's ========")
employe1 = Employee()
employe1.input()

print("======== Second Employee Detail's ========")
employe2 = Employee()
employe2.input()


employe1.show()
employe2.show()