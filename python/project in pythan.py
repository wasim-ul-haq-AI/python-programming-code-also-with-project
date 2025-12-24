//Student Management System


students = []

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    students.append({"roll": roll, "name": name, "marks": marks})
    print("Student added successfully")

def view_students():
    if not students:
        print("No students found")
    for s in students:
        print(s)

def search_student():
    roll = input("Enter Roll No to search: ")
    for s in students:
        if s["roll"] == roll:
            print(s)
            return
    print("Student not found")

def delete_student():
    roll = input("Enter Roll No to delete: ")
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted")
            return
    print("Student not found")

while True:
    print("\n1.Add Student  2.View Students  3.Search Student  4.Delete Student  5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")



/////////////////////////////////////////////////////////////////////////////////////////



//ATM Machine Simulation (OOP Based)


class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def check_balance(self):
        print("Your Balance:", self.balance)

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdraw Successful")
        else:
            print("Insufficient Balance")

atm = ATM(1000)

while True:
    print("\n1.Check Balance  2.Deposit  3.Withdraw  4.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        atm.check_balance()
    elif choice == "2":
        amt = int(input("Enter amount: "))
        atm.deposit(amt)
    elif choice == "3":
        amt = int(input("Enter amount: "))
        atm.withdraw(amt)
    elif choice == "4":
        print("Thank you for using ATM")
        break
    else:
        print("Invalid choice")

