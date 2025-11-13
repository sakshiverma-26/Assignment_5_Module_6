
student_marks = {
    "Sakshi": 89,
    "Amit": 76,
    "Priya": 92,
    "Rahul": 85,
    "Sneha": 90
}


name = input("Enter the student's name: ")

if name in student_marks:
    print(f"{name}'s marks are: {student_marks[name]}")
else:
    print("Student not found in records.")
