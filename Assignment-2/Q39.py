# Name: U K Prajapati
# Assignment 2 - Q39: Check prime number using a loop

number = int(input("Enter an integer: "))

if number <= 1:
    print("Not a prime number.")
else:
    is_prime = True
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime number.")
    else:
        print("Not a prime number.")
