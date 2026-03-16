#Nested Dictionary
students = {
      'S001': {'name': 'Alice', 'marks': 85},
      'S002': {'name': 'Bob', 'marks': 90}
  }
print(students['S002']['marks'])
students['S003']={'name':'Nila','marks':80}
print(f"All_Student:{students}")
for student in students.values():
    print(student['name'])