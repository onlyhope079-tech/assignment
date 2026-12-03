# Q40: Write a program to print all prime numbers within a given range.
def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


try:
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))

    if start > end:
        start, end = end, start

    primes = [number for number in range(start, end + 1) if is_prime(number)]
    print("Prime numbers:", *primes)
except ValueError:
    print("Please enter valid integers.")
