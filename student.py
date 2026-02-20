class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll   # This MUST match the name 'roll' used in file_handler
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "Fail"

    def __str__(self):
        return f"{self.roll},{self.name},{self.marks}"