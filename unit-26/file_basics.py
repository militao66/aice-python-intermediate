filename = "notes.txt"

lines_to_write = [
    "Python makes file handling straightforward.\n",
    "Using the with statement automatically closes the file.\n",
    "Write mode ('w') creates a file or overwrites an existing one.\n",
    "The readlines() method returns a list of all lines in the file.\n",
    "Calling strip() removes the trailing newline character.\n",
]

with open(filename, "w") as file:
    file.writelines(lines_to_write)

with open(filename, "r") as file:
    lines = file.readlines()

for index, line in enumerate(lines, start=1):
    print(f"{index}. {line.strip()}")
