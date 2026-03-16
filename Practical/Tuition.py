#Student Class 
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade
        self.fees_paid = 0
        self.marks = {}

    def record_payment(self, amount):
        self.fees_paid += amount
        print(f"{self.name} paid Rs.{amount}")

    def record_marks(self, subject, mark):
        self.marks[subject] = mark
        print(f"{self.name} marks recorded for {subject}")


# TuitionClass
class TuitionClass:
    def __init__(self, subject, teacher):
        self.subject = subject
        self.teacher = teacher
        self.students = []
        self.student_dict = {}

    def register_student(self, student):
        if student.student_id in self.student_dict:
            print(f"{student.name} is already registered in {self.subject}")
        else:
            self.students.append(student)
            self.student_dict[student.student_id] = student
            print(f"{student.name} registered in {self.subject}")

    def generate_fee_reminder(self):
        print(f"--- Fee Reminder List for {self.subject} ---\n")
        for student in self.students:
            if student.fees_paid < 1000:
                print(f"{student.name} has pending fees")

    def show_class_report(self):
        print(f"--- {self.subject} Class Report ---\n")
        for student in self.students:
            marks = student.marks.get(self.subject, "Not Recorded")
            print(f"ID: {student.student_id}, Name: {student.name}, Fees Paid: {student.fees_paid}, Marks: {marks}")


# Inheritance (ScienceClass(TuitionClass))
class ScienceClass(TuitionClass):
    def __init__(self, teacher):
        super().__init__("Science", teacher)


class MathsClass(TuitionClass):
    def __init__(self, teacher):
        super().__init__("Maths", teacher)


#  Main Program 
science = ScienceClass("Mr. Kumar")
maths = MathsClass("Mrs. Devi")
students = {}  #dictionary 

def menu():
    while True:
        print("--- Tuition Class Management Menu ---\n")
        print("1. Add Student")
        print("2. Register Student to Class")
        print("3. Record Payment")
        print("4. Record Marks")
        print("5. Show Class Report")
        print("6. Fee Reminder")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":        # IF / elif / else
            sid = int(input("Enter Student ID: "))
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            student = Student(sid, name, grade)
            students[sid] = student
            print(f"Student {name} added successfully!")

        elif choice == "2":
            sid = int(input("Enter Student ID: "))
            cls = input("Enter Class (Science/Maths): ")
            if sid in students:
                student = students[sid]
                if cls == "science":
                    science.register_student(student)
                elif cls == "maths":
                    maths.register_student(student)
                else:
                    print("Invalid class name!")
            else:
                print("Student ID not found.")

        elif choice == "3":
            sid = int(input("Enter Student ID: "))
            amount = float(input("Enter Payment Amount: "))
            if sid in students:
                students[sid].record_payment(amount)
            else:
                print("Student ID not found.")

        elif choice == "4":
            sid = int(input("Enter Student ID: "))
            cls = input("Enter Class (Science/Maths): ")
            mark = float(input("Enter Marks: "))
            if sid in students:
                student = students[sid]
                if cls == "science":
                    student.record_marks("Science", mark)
                elif cls == "maths":
                    student.record_marks("Maths", mark)
                else:
                    print("Invalid class name!")
            else:
                print("Student ID not found.")

        elif choice == "5":
            cls = input("Enter Class (Science/Maths): ")
            if cls == "science":
                science.show_class_report()
            elif cls == "maths":
                maths.show_class_report()
            else:
                print("Invalid class name")

        elif choice == "6":
            cls = input("Enter Class (Science/Maths): ")
            if cls == "science":
                science.generate_fee_reminder()
            elif cls == "maths":
                maths.generate_fee_reminder()
            else:
                print("Invalid class name")

        elif choice == "7":
            print("Exiting Program.")
            break

        else:
            print("Invalid Choice Try again.")

# menu   Call
menu()