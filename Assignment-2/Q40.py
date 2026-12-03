# Name: U K Prajapati
# Assignment 2 - Q40: Prime numbers within a range

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print("Prime numbers:")
for number in range(max(2, start), end + 1):
    is_prime = True
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            is_prime = False
            break
    if is_prime:
        print(number, end=" ")
print()
