# Assignment 4 - Q38: Local and global variables with the same name

value = "Global value"

def show_value():
    value = "Local value"
    print("Inside function:", value)

show_value()
print("Outside function:", value)
