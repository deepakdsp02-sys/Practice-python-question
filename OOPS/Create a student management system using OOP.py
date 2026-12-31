class Student:

    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks

    def display(self):
        print("ID:", self.student_id)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.get_grade())

    def get_grade(self):

        if self.marks >= 90:
            return "A"

        elif self.marks >= 75:
            return "B"

        elif self.marks >= 60:
            return "C"

        elif self.marks >= 40:
            return "D"

        else:
            return "Fail"


class StudentManagement:

    def __init__(self):
        self.students = []

    def add_student(self):

        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))

        if not 0 <= marks <= 100:
            print("Invalid marks!")
            return

        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        student = Student(student_id, name, marks)

        self.students.append(student)

        print("Student added successfully!")

    def display_students(self):

        if not self.students:
            print("No students found!")
            return

        for student in self.students:
            print("-------------------")
            student.display()

    def search_student(self):

        student_id = int(input("Enter Student ID: "))

        for student in self.students:

            if student.student_id == student_id:
                student.display()
                return

        print("Student not found!")

    def update_student(self):

        student_id = int(input("Enter Student ID: "))

        for student in self.students:

            if student.student_id == student_id:

                student.name = input("Enter New Name: ")
                student.marks = float(input("Enter New Marks: "))

                if not 0 <= student.marks <= 100:
                    print("Invalid marks!")
                    return

                print("Student updated successfully!")
                return

        print("Student not found!")

    def delete_student(self):

        student_id = int(input("Enter Student ID: "))

        for student in self.students:

            if student.student_id == student_id:

                self.students.remove(student)

                print("Student deleted successfully!")
                return

        print("Student not found!")


# Main Program

system = StudentManagement()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        system.add_student()

    elif choice == "2":
        system.display_students()

    elif choice == "3":
        system.search_student()

    elif choice == "4":
        system.update_student()

    elif choice == "5":
        system.delete_student()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")