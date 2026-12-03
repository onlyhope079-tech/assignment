# Assignment 5 - Q40: Merge the contents of two files into a third file

first_file = "first_part.txt"
second_file = "second_part.txt"
merged_file = "merged_output.txt"

try:
    with open(first_file, "x") as file:
        file.write("This is the first file.\n")
except FileExistsError:
    pass

try:
    with open(second_file, "x") as file:
        file.write("This is the second file.\n")
except FileExistsError:
    pass

with open(first_file, "r") as file:
    first_content = file.read()

with open(second_file, "r") as file:
    second_content = file.read()

with open(merged_file, "w") as file:
    file.write(first_content)
    file.write(second_content)

print("Files merged into", merged_file)
