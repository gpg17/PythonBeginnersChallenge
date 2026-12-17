names = ["Aman", "Neha", "Rohan", "Priya", "Kabir"]
target = input("Enter a name to search: ")

if target in names:
    print(f"{target} exists in the list.")
else:
    print(f"Sorry, {target} does not exist in the list.")
