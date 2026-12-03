# Assignment 5 - Q31: Count vowels in a file

file_name = "vowels_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python programming is interesting.")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    content = file.read().lower()

count = 0
for character in content:
    if character in "aeiou":
        count += 1

print("Number of vowels:", count)
