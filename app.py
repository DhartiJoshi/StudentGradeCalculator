
name = input("Enter student name: ")
marks = float(input("Enter marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Student:", name)
print("Marks:", marks)
print("Grade:", grade)

print("Thank you for using Student Grade Calculator!")