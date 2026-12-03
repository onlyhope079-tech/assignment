# Q30: Write a program to calculate electricity charges using different slabs with nested if statements.
# Illustrative slabs (not an official tariff):
# First 100 units: Rs. 1.50 per unit
# Next 100 units: Rs. 2.50 per unit
# Above 200 units: Rs. 4.00 per unit

units = float(input("Enter electricity units consumed: "))

if units < 0:
    print("Units cannot be negative.")
else:
    if units <= 100:
        bill = units * 1.50
    elif units <= 200:
        bill = (100 * 1.50) + (units - 100) * 2.50
    else:
        bill = (100 * 1.50) + (100 * 2.50) + (units - 200) * 4.00

    print("Electricity bill: Rs.", round(bill, 2))
