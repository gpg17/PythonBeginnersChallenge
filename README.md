# Task 2: Python Beginner Challenge

This repository contains all completed Python fundamentals exercises (Part 1) and the command-line **Student Management System** mini-project (Part 2).

## Repository Contents
- **Part 1 — Python Fundamentals (`.py` files):**
  - `hello.py` — Introduction
  - `variable.py` — Student Details
  - `numbers.py` — Basic Arithmetic Operations
  - `temperature.py` — Celsius to Fahrenheit temperature conversion
  - `rectangle.py` — Area and perimeter of a rectangle
  - `evenodd.py` — Even or odd number checker
  - `grades.py` — Grade calculator using `if-elif-else`
  - `leapyear.py` — Leap year checker
  - `calculator.py` — Simple arithmetic calculator
  - `natural.py` — Print numbers from 1 to 100
  - `multitable.py` — Multiplication table generator
  - `sumnatural.py` — Sum of numbers from 1 to N
  - `prime.py` — Prime numbers between 1 and 100
  - `subject.py` — List of five subjects
  - `marks.py` — Total, average, highest, and lowest of 5 marks
  - `dictionary.py` — Student details stored in a dictionary
  - `search.py` — Search for a name in a list
  - `string.py` — Character frequency counter in a string
  - `funlargest.py` — Function to find the largest of three numbers
  - `funprime.py` — Function to check whether a number is prime
  - `funmarks.py` — Function to calculate average from a list of marks
  - `funcalculator.py` — Calculator using separate functions
  - `readfile.py` — Write text to `example.txt` and read it back
  - `studentfile.py` — Save and display student name and marks in a file
- **Part 2 — Mini-Project:**
  - `studentmgmtsys.py` — Menu-driven Student Management System
  - `students.txt` — Text file storing persistent student records

---

## How to Run the Project
1. Ensure **Python 3** is installed on your system.
2. Clone or download this repository to your computer.
3. Open a terminal or command prompt inside the repository folder.
4. To run any Part 1 exercise (for example):
   ```bash
   python hello.py
   ```
5. To launch the Student Management System:
   ```bash
   python studentmgmtsys.py
   ```

---

## Python Concepts Used
- **Variables & Data Types:** Used `int`, `float`, `str`, and `bool` to store user inputs, student details, and calculation results.
- **Conditional Statements & Loops:** Used `if-elif-else` for menu navigation and validation, alongside `while` and `for` loops to keep the menu running and iterate over student records.
- **Functions:** Organized the project into modular functions (`load_students`, `save_students`, `add_student`, `view_students`, `search_student`, `calculate_average`, and `main`) to keep the code clean and reusable.
- **File Handling:** Used Python's built-in `open()` function with read (`"r"`) and write (`"w"`) modes to store student records in a plain text file (`students.txt`) so data remains saved after restarting the program.

---

## Program Screenshots

### 1. Adding a Student
![Add Student](add.png)

### 2. Viewing All Students
![View All Students](review.png)

### 3. Searching a Student by Roll Number
![Search Student](search.png)
