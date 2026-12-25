import os

source_file = "raw_notes.txt"
output_file = "summary_report.txt"

# Ensure a source file exists for demonstration
if not os.path.exists(source_file):
    sample_lines = [
        "  ada - data science - 92  \n",
        "\n",
        "chidi - backend engineering - 88\n",
        "  zainab - ui/ux design - 95\n",
        "   \n",
        "tunde - cloud architecture - 84\n",
    ]
    with open(source_file, "w") as file:
        file.writelines(sample_lines)

# 1. READ: Load raw lines from the source file
with open(source_file, "r") as file:
    raw_lines = file.readlines()

# 2. PROCESS: Clean whitespace, skip blank lines, and format in memory
cleaned_records = []
for line in raw_lines:
    stripped = line.strip()
    if stripped:  # Filter out empty lines
        cleaned_records.append(stripped.title())

report_lines = [
    "=== FORMATTED STUDENT REPORT ===\n",
    f"Total records processed: {len(cleaned_records)}\n",
    "-" * 32 + "\n",
]

for index, record in enumerate(cleaned_records, start=1):
    report_lines.append(f"{index}. {record}\n")

# 3. WRITE: Save the formatted report to a new output file
with open(output_file, "w") as file:
    file.writelines(report_lines)

print(f"Report written to {output_file} ({len(cleaned_records)} records).")
