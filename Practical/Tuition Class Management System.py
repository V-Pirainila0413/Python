# Class Student
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade
        self.fees_paid = 0
        self.marks = {}
#def record payment
    def record_payment(self, amount):
        self.fees_paid += amount
        print(f"{self.name} paid Rs.{amount}")

    def record_marks(self, subject, mark):
        self.marks[subject] = mark
        print(f"{self.name} marks recorded for {subject}")


# class TuitionClass
class TuitionClass:
    def __init__(self, subject, teacher):
        self.subject = subject
        self.teacher = teacher
        self.students = [] # List
        self.student_dict = {} # Dictionary

#def register_student
    def register_student(self, student):
        self.students.append(student)
        self.student_dict[student.student_id] = student
        print(f"{student.name} registered in {self.subject}")

#def generate_fee_reminder
    def generate_fee_reminder(self):
        print("\n--- Fee Reminder List ---")
        for student in self.students: #For Loop
            if student.fees_paid < 1000:
                print(f"Reminder: {student.name} has pending fees")

# Inheritance[ScienceClass]
class ScienceClass(TuitionClass):
    def __init__(self, teacher):
        super().__init__("Science", teacher)

# Inheritance [MathsClass]
class MathsClass(TuitionClass):
    def __init__(self, teacher):
        super().__init__("Maths", teacher)

# Main Program
science = ScienceClass("Mr. Kumar")
maths = MathsClass("Mrs. Devi")

# Create Students
s1 = Student(1, "Arun", 10)
s2 = Student(2, "Bala", 10)

# Register Students
science.register_student(s1)
maths.register_student(s2)

# Record Payment
s1.record_payment(500)
s2.record_payment(1200)

# Record Marks
s1.record_marks("Science", 85)
s2.record_marks("Maths", 90)

# Generate Fee Reminder
science.generate_fee_reminder()
maths.generate_fee_reminder()
