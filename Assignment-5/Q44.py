# Assignment 5 - Q44: Delete a file using os.remove()

import os

file_name = "delete_sample_created_by_program.txt"

# Create this dedicated sample file before deleting it.
with open(file_name, "w") as file:
    file.write("This sample file will be deleted by this program.")

if os.path.isfile(file_name):
    os.remove(file_name)
    print("The sample file was deleted.")
else:
    print("Sample file not found.")
