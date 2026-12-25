import os

filename = "records.txt"

initial_records = [
    "Record 1: Ada - Data Science\n",
    "Record 2: Chidi - Backend Engineering\n",
    "Record 3: Zainab - UI/UX Design\n",
]

with open(filename, "w") as file:
    file.writelines(initial_records)

additional_records = [
    "Record 4: Tunde - Cloud Architecture\n",
    "Record 5: Amaka - Cybersecurity\n",
]

with open(filename, "a") as file:
    file.writelines(additional_records)

if os.path.exists(filename):
    with open(filename, "r") as file:
        print(f"Contents of {filename}:")
        for line in file:
            print(line.strip())
else:
    print(f"Error: {filename} does not exist.")
