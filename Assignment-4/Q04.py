# Q4: Write a program to demonstrate type conversion using int(), float() and str().
# Assignment 4 - Q4: Demonstrate int(), float() and str()

value = input("Enter a number: ")

integer_value = int(value)
float_value = float(value)
string_value = str(integer_value)

print("Integer value:", integer_value)
print("Float value:", float_value)
print("String value:", string_value)
print("Type of integer:", type(integer_value))
print("Type of float:", type(float_value))
print("Type of string:", type(string_value))
