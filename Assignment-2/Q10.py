number = abs(int(input("Enter a two-digit number: ")))

if 10 <= number <= 99:
    tens = number // 10
    units = number % 10
    print("Sum of digits:", tens + units)
else:
    print("Please enter a two-digit number.")
