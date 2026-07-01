class Student:
    def __init__(self, name, rollnumber, marks):
        self.sname = name
        self.srollnumber = rollnumber
        self.smarks = marks


# list to store students
students = []


# ADD student
def add_student():
    name = input("Enter student name: ")
    rollnumber = int(input("Enter roll number: "))
    marks = int(input("Enter marks: "))

    s = Student(name, rollnumber, marks)
    students.append(s)

    print("Student added successfully")


# DISPLAY students
def display_students():
    if len(students) == 0:
        print("No students found")
    else:
        for s in students:
            print("Name:", s.sname)
            print("Roll Number:", s.srollnumber)
            print("Marks:", s.smarks)
            print("------------------")


# DELETE student
def delete_student():
    rollnumber = int(input("Enter roll number to delete: "))

    for s in students:
        if s.srollnumber == rollnumber:
            students.remove(s)
            print("Student deleted successfully")
            return

    print("Student not found")


# UPDATE student
def update_student():
    rollnumber = int(input("Enter roll number to update: "))

    for s in students:
        if s.srollnumber == rollnumber:
            print("Student found!")

            new_name = input("Enter new name (press Enter to skip): ")
            new_marks = input("Enter new marks (press Enter to skip): ")

            if new_name != "":
                s.sname = new_name

            if new_marks != "":
                s.smarks = int(new_marks)

            print("Student updated successfully")
            return

    print("Student not found")


# MAIN MENU LOOP
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Delete Student")
    print("4. Update Student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        delete_student()

    elif choice == 4:
        update_student()

    elif choice == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice, try again")