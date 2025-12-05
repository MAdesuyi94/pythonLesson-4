num_grades = 0
grade = int(input("Please enter a grade: "))
while grade != -1:
    if grade >= 90:
        print("Letter Grade: A")
    elif grade >= 80:
        print("Letter Grade: B")
    elif grade >= 70:
        print("Letter Grade: C")
    elif grade >= 60:
        print("Letter Grade: D")
    else:
        print("Letter Grade: F")
    num_grades += 1
    print(f"Number of Grades: {num_grades}")
    grade = int(input("Please enter a grade: "))
