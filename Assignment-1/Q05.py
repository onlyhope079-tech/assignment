# Q5: Write a program to demonstrate the use of valid and invalid Python identifiers.
# Assignment 1 - Q5: Valid and invalid identifiers

valid_names = ["student_name", "age1", "_total", "marks"]
invalid_names = ["1student", "student-name", "class", "my name"]

print("Valid identifiers:")
for name in valid_names:
    print(name)

print("\nInvalid identifiers:")
for name in invalid_names:
    print(name)
