# Q46: Write a program to accept five subject marks from the user and display their total.
marks = []
for i in range(5):
    mark = float(input("Enter mark " + str(i + 1) + ": "))
    marks.append(mark)
print("Total marks:", sum(marks))
