name = input("Enter student name: ")
marks = input("Enter student marks: ")

with open("students.txt", "a") as file:
    file.write(f"Name: {name}, Marks: {marks}\n")

print("\n--- Saved Data ---")
with open("students.txt", "r") as file:
    print(file.read())
