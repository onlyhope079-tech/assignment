languages = ["Python", "C", "Java", "C++"]

print("Available languages:", languages)
choice = input("Enter a language to search: ")

print("Using 'in':", choice in languages)
print("Using 'not in':", choice not in languages)
