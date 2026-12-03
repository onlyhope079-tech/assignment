# Q13: Write a program to write multiple lines into a file using the writelines() function.
# Assignment 5 - Q13: Write multiple lines using writelines()

file_name = "lines.txt"
lines = ["First line\n", "Second line\n", "Third line\n"]

with open(file_name, "w") as file:
    file.writelines(lines)

print("Lines written successfully.")
