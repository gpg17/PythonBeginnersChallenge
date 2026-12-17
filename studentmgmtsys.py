import os

FILE_NAME = "students.txt"

def load_students():
    """Load student records from a plain text file."""
    students = []
    if not os.path.exists(FILE_NAME):
        return students

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) == 3:
                    roll_no, name, marks_str = parts
                    marks = [float(m) for m in marks_str.split(",") if m]
                    students.append({
                        "roll_no": roll_no,
                        "name": name,
                        "marks": marks
                    })
    except (ValueError, IOError):
        print("Warning: Could not read some records from the file.")
    return students

def save_students(students):
    """Save all student records to a plain text file."""
    with open(FILE_NAME, "w") as file:
        for s in students:
            marks_str = ",".join(map(str, s["marks"]))
            file.write(f"{s['roll_no']}|{s['name']}|{marks_str}\n")

def add_student(students):
    """Collect student details and save to file."""
    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()

    if not name or not roll_no:
        print("Error: Name and roll number cannot be empty.")
        return

    if "|" in name or "|" in roll_no:
        print("Error: '|' character is not allowed.")
        return

    for s in students:
        if s["roll_no"] == roll_no:
            print("Error: A student with this roll number already exists.")
            return

    try:
        marks_input = input("Enter marks separated by spaces (e.g. 85 90 78): ")
        marks = [float(m) for m in marks_input.split()]
        if not marks:
            print("Error: Please enter at least one mark.")
            return
    except ValueError:
        print("Invalid input! Marks must be numbers.")
        return

    students.append({
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    })
    save_students(students)
    print(f"Student '{name}' added successfully!")

def view_students(students):
    """Display all saved student records."""
    if not students:
        print("\nNo student records found.")
        return

    print("\n--- All Student Records ---")
    for s in students:
        marks_str = ", ".join(map(str, s["marks"]))
        print(f"Roll No: {s['roll_no']} | Name: {s['name']} | Marks: [{marks_str}]")

def search_student(students):
    """Search for a student using their roll number."""
    roll_no = input("Enter roll number to search: ").strip()
    for s in students:
        if s["roll_no"] == roll_no:
            marks_str = ", ".join(map(str, s["marks"]))
            print(f"\nRecord Found -> Roll No: {s['roll_no']} | Name: {s['name']} | Marks: [{marks_str}]")
            return
    print("Student not found.")

def calculate_average(students):
    """Calculate and display a student's average marks."""
    roll_no = input("Enter roll number to calculate average: ").strip()
    for s in students:
        if s["roll_no"] == roll_no:
            avg = sum(s["marks"]) / len(s["marks"])
            print(f"\n{s['name']} (Roll No: {s['roll_no']}) - Average Marks: {avg:.2f}")
            return
    print("Student not found.")

def main():
    students = load_students()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student by roll number")
        print("4. Calculate average marks")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            calculate_average(students)
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
