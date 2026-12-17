marks = []

for i in range(5):
    mark = float(input(f"Enter marks of Subject {i + 1} (Out of 100): "))
    marks.append(mark)

print("Total Marks:", sum(marks))
print("Average Marks:", sum(marks) / len(marks))
print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))
