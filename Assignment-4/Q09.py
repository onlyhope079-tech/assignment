# Q9: Write a program to calculate the value of sine, cosine and tangent for a given angle.
# Assignment 4 - Q9: Demonstrate sin(), cos() and tan()

import math

angle = float(input("Enter angle in degrees: "))
radians = math.radians(angle)

print("Sine:", math.sin(radians))
print("Cosine:", math.cos(radians))
print("Tangent:", math.tan(radians))
