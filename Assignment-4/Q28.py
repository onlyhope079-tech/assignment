# Q28: Write a function to calculate simple interest using arguments and a return statement.
# Assignment 4 - Q28: Calculate simple interest using arguments and return value

def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time in years: "))

print("Simple interest:", simple_interest(principal, rate, time))
