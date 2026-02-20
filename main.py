from student import Student
import file_handler

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))
        student = Student(roll, name, marks)
        file_handler.add_student(student)
        print("Student Added Successfully!")

    elif choice == "2":
        file_handler.view_students()

    elif choice == "3":
        break

    else:
        print("Invalid Choice")