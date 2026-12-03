# Q13: Write a function to calculate the area of a circle.
# Assignment 4 - Q13: Calculate area of a circle using a function

def circle_area(radius):
    return 3.14159 * radius * radius

radius = float(input("Enter radius: "))
if radius >= 0:
    print("Area of circle:", circle_area(radius))
else:
    print("Radius cannot be negative.")
