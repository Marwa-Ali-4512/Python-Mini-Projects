
print("     ❁   STUDENT GRADE CALCULATOR  ❁    ")

name = input("Enter student name: ")

try:
    subjects = int(input("How many subjects? "))

    if subjects <= 0:
        print("Enter a valid number of subjects.")
    else:
        total = 0

        for i in range(subjects):
            marks = float(input(f"Enter marks for subject {i + 1}: "))

            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100.")
                break

            total += marks

        else:
            percentage = total / subjects

            if percentage >= 80:
                grade = "A"
            elif percentage >= 70:
                grade = "B"
            elif percentage >= 60:
                grade = "C"
            elif percentage >= 50:
                grade = "D"
            else:
                grade = "F"

            print("\n===== RESULT =====")
            print("Student:", name)
            print("Total Marks:", total, "/", subjects * 100)
            print("Percentage:", round(percentage, 2), "%")
            print("Grade:", grade)

except ValueError:
    print("Please enter valid numbers.")
