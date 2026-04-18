import re

input_file = "data/raw/correct_marathi.txt"
output_file = "data/raw/correct_marathi_clean.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

cleaned = []
for line in lines:
    line = re.sub(r"^\d+\.\s*", "", line)
    if line.strip():
        cleaned.append(line.strip())

with open(output_file, "w", encoding="utf-8") as f:
    for line in cleaned:
        f.write(line + "\n")

print("✅ Numbers removed. Clean file created.")
