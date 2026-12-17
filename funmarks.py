def calculate_average(marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)

# Take marks input from the user
user_input = input("Enter marks separated by spaces: ")
marks_list = [float(m) for m in user_input.split()]

print("Average Marks:", calculate_average(marks_list))
