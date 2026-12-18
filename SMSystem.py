
students = []

# Function to add student
def add_student():
    try:
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")

        marks = []
        for i in range(3):
            mark = float(input(f"Enter marks of subject {i+1}: "))
            marks.append(mark)

        total = sum(marks)
        percentage = (total / 300) * 100

        student = {
            "name": name,
            "roll": roll,
            "marks": marks,
            "total": total,
            "percentage": percentage
        }

        students.append(student)
        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Enter numbers for marks.")


# Function to display students
def display_students():
    if len(students) == 0:
        print("No student records found.")
    else:
        for student in students:
            print("\nName:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            print("Total:", student["total"])
            print("Percentage:", round(student["percentage"], 2), "%")


# Function to save records
def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(str(student) + "\n")

    print("Records saved successfully!")


# Function to read records
def read_students():
    try:
        with open("students.txt", "r") as file:
            print("\nSaved Student Records:")
            print(file.read())

    except FileNotFoundError:
        print("File not found! Save records first.")


# Main program
while True:
    print("\n     ❁   STUDENT MANAGEMENT SYSTEM  ❁    ")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Save Records")
    print("4. Read Records")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        save_students()

    elif choice == "4":
        read_students()

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Try again.")
