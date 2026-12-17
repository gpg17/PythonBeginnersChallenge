with open("example.txt", "w") as file:
    file.write("Hello! This text was written to a file using Python.")

with open("example.txt", "r") as file:
    content = file.read()
    print("File Content:", content)
