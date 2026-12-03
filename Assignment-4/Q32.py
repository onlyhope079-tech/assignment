# Q32: Write a function to demonstrate variable-length arguments using *args.
# Assignment 4 - Q32: Demonstrate variable-length arguments using *args

def calculate_sum(*numbers):
    total = 0
    for number in numbers:
        total += number
    return total

print("Sum:", calculate_sum(10, 20, 30))
print("Sum:", calculate_sum(5, 15, 25, 35, 45))
