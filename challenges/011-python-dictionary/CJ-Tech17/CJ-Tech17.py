"""
STUDENT RECORDS MANAGEMENT SYSTEM
Challenge 011 - Python Dictionary Operations
Developer: Joshua Onofe (CJ-Tech17)
"""

import json
import os

# File used to store student records permanently.
DATA_FILE = os.path.join(os.path.dirname(__file__), "students.json")


# Load existing student records from the JSON file.
def load_students():
    if not os.path.exists(DATA_FILE):
        return {}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, dict) else {}

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read student data. Starting with an empty dictionary.")
        return {}


# Save student records to the JSON file.
def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


# Generate unique student IDs automatically.
def generate_student_id(students):
    existing_numbers = []

    for student_id in students.keys():
        if student_id.startswith("STU"):
            number = student_id[3:]

            if number.isdigit():
                existing_numbers.append(int(number))

    next_number = max(existing_numbers, default=0) + 1

    return f"STU{next_number:03d}"


# Collect non-empty text input.
def get_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty. Please try again.")


# Collect and validate integer input.
def get_integer(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))

            if minimum <= value <= maximum:
                return value

            print(f"Enter a number between {minimum} and {maximum}.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Display one student's complete profile.
def display_student(student_id, student):
    profile = student.get("profile", {})
    academic = student.get("academic", {})

    print("\n" + "-" * 40)
    print(f"Student ID : {student_id}")
    print(f"Name       : {profile.get('name', 'N/A')}")
    print(f"Age        : {profile.get('age', 'N/A')}")
    print(f"Course     : {academic.get('course', 'N/A')}")
    print(f"Score      : {academic.get('score', 'N/A')}")
    print("-" * 40)


# 1. ADD: Create a new student dictionary.
def add_student(students):
    print("\n===== REGISTER NEW STUDENT =====")

    name = get_text("Enter student name: ")
    age = get_integer("Enter student age: ", 5, 100)
    course = get_text("Enter course: ")
    score = get_integer("Enter score (0-100): ", 0, 100)

    student_id = generate_student_id(students)

    # Nested dictionary: profile and academic information.
    students[student_id] = {
        "profile": {
            "name": name,
            "age": age
        },
        "academic": {
            "course": course,
            "score": score
        }
    }

    save_students(students)

    print(f"\nStudent registered successfully!")
    print(f"Generated Student ID: {student_id}")


# 2. READ: Display all student records.
def view_students(students):
    print("\n===== ALL STUDENT RECORDS =====")

    if not students:
        print("No student records found.")
        return

    # Loop through dictionary keys and their corresponding values.
    for student_id, student in students.items():
        display_student(student_id, student)


# 3. SEARCH: Find a student using .get().
def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = get_text("Enter Student ID: ").upper()

    # .get() safely retrieves a record without raising KeyError.
    student = students.get(student_id)

    if student is None:
        print("Student not found.")
        return

    display_student(student_id, student)


# 4. UPDATE: Modify an existing dictionary value.
def update_student(students):
    print("\n===== UPDATE STUDENT RECORD =====")

    student_id = get_text("Enter Student ID: ").upper()

    student = students.get(student_id)

    if student is None:
        print("Student not found.")
        return

    display_student(student_id, student)

    print("\nWhat would you like to update?")
    print("1. Student name")
    print("2. Student age")
    print("3. Course")
    print("4. Score")

    choice = input("Select an option: ").strip()

    if choice == "1":
        student["profile"]["name"] = get_text("Enter new name: ")

    elif choice == "2":
        student["profile"]["age"] = get_integer(
            "Enter new age: ", 5, 100
        )

    elif choice == "3":
        student["academic"]["course"] = get_text("Enter new course: ")

    elif choice == "4":
        student["academic"]["score"] = get_integer(
            "Enter new score (0-100): ", 0, 100
        )

    else:
        print("Invalid option. No changes were made.")
        return

    save_students(students)
    print("\nStudent record updated successfully!")


# 5. DELETE: Remove a student dictionary entry.
def delete_student(students):
    print("\n===== DELETE STUDENT RECORD =====")

    student_id = get_text("Enter Student ID: ").upper()

    student = students.get(student_id)

    if student is None:
        print("Student not found.")
        return

    display_student(student_id, student)

    confirmation = input(
        "Are you sure you want to delete this record? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        # del removes the selected key-value pair.
        del students[student_id]

        save_students(students)
        print("Student record deleted successfully!")

    else:
        print("Deletion cancelled.")


# 6. STATISTICS: Calculate useful information from records.
def show_statistics(students):
    print("\n===== STUDENT STATISTICS =====")

    if not students:
        print("No records available for statistics.")
        return

    scores = []

    for student in students.values():
        academic = student.get("academic", {})
        score = academic.get("score")

        if isinstance(score, (int, float)):
            scores.append(score)

    total_students = len(students)

    if not scores:
        print("No valid student scores available.")
        return

    average_score = sum(scores) / len(scores)
    highest_score = max(scores)
    lowest_score = min(scores)

    print(f"Total Students : {total_students}")
    print(f"Average Score  : {average_score:.2f}")
    print(f"Highest Score  : {highest_score}")
    print(f"Lowest Score   : {lowest_score}")


# 7. INTERACTIVE UPDATE: Update a record using user input.
def interactive_update(students):
    print("\n===== QUICK SCORE UPDATE =====")

    student_id = get_text("Enter Student ID: ").upper()

    student = students.get(student_id)

    if student is None:
        print("Student not found.")
        return

    old_score = student.get("academic", {}).get("score", "N/A")

    print(f"Current score: {old_score}")

    new_score = get_integer("Enter new score (0-100): ", 0, 100)

    student["academic"]["score"] = new_score

    save_students(students)

    print(f"Score updated successfully to {new_score}!")


# Main application menu.
def main():
    students = load_students()

    while True:
        print("\n")
        print("=" * 45)
        print("       STUDENT RECORDS MANAGEMENT SYSTEM")
        print("              Developer: CJ-Tech17")
        print("=" * 45)

        print("1. Register New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Record")
        print("5. Delete Student Record")
        print("6. View Student Statistics")
        print("7. Quick Score Update")
        print("8. Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            show_statistics(students)

        elif choice == "7":
            interactive_update(students)

        elif choice == "8":
            print("\nThank you for using the Student Records Management System.")
            print("Developed by Joshua Onofe (CJ-Tech17).")
            break

        else:
            print("Invalid choice. Please select an option from 1 to 8.")


# Start the application.
if __name__ == "__main__":
    main()
