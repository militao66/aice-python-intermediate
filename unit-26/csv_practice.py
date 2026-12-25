import csv

filename = "students.csv"
fieldnames = ["name", "track", "score"]

records = [
    {"name": "Ada", "track": "Data Science", "score": 92},
    {"name": "Chidi", "track": "Backend Engineering", "score": 88},
    {"name": "Zainab", "track": "UI/UX Design", "score": 95},
    {"name": "Tunde", "track": "Cloud Architecture", "score": 84},
]

with open(filename, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

with open(filename, "r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"Name: {row['name']} | Track: {row['track']} | Score: {row['score']}")
