# Q22: Write a program to demonstrate opening a file in write mode (w).
# Assignment 5 - Q22: Open a file in write mode

file_name = "write_mode.txt"

file = open(file_name, "w")
file.write("This text is written using write mode.")
file.close()

print("File written and closed.")
