#Nested Tuple Access
student=('Alice',20,(85,90,78))
name,age,marks=student
print(name)
print(marks)
Ave=sum (marks)/3
print(Ave)
print(f"Average:{Ave:.2f}")
