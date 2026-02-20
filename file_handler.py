import os

def add_student(student):
    with open("data.txt", "a") as file:
        file.write(f"{student.roll},{student.name},{student.marks}\n")

def view_students():
    if not os.path.exists("data.txt"):
        print("No data found!")
        return
    
    print("\n--- Student List ---")
    with open("data.txt", "r") as file:
        for line in file:
            # line break
            data = line.strip().split(",")
            if len(data) == 3:
                roll, name, marks = data
                print(f"Roll: {roll} | Name: {name} | Marks: {marks}")
    print("--------------------")