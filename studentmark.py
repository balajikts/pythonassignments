student_name = input("Enter student name: ")
marks = float(input("Enter marks (0-100): "))

if not 0 <= marks <= 100:
    print("Invalid marks. Enter a value between 0 and 100.")
elif marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"

if 0 <= marks <= 100:
    print(f"\nStudent: {student_name}")
    print(f"Marks: {marks:g}")
    print(f"Grade: {grade}")