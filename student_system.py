# Empty list to store all student records
students = []

# Minimum percentage required to pass
PASS_MARK = 35.0


def add_student():
    print("\n--- Add New Student ---")
    roll_no = input("Enter Roll Number: ").strip()
    name = input("Enter Student Name: ").strip()

    # Take marks for 3 subjects
    marks = []
    for i in range(1, 4):
        m = float(input(f"Enter marks for Subject {i} (0-100): "))
        marks.append(m)

    # Create a dictionary for a single student
    student = {"roll_no": roll_no, "name": name, "marks": marks}

    # Add the student dictionary to the main list
    students.append(student)
    print("Student added successfully!")


def view_students():
    print("\n--- List of All Students ---")
    if len(students) == 0:
        print("No records found yet.")
        return

    for s in students:
        print(
            f"Roll No: {s['roll_no']} | Name: {s['name']} | Marks:"
            f" {s['marks']}"
        )


# Main program loop (keeps showing the menu until Exit is selected)
while True:
    print("\n=== STUDENT MANAGEMENT SYSTEM ===")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid option! Please enter 1, 2, or 3.")
        