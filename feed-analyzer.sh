#!/bin/bash

# Define the input file
INPUT_FILE="twitter_dataset.csv"

# Check if the file exists before processing
if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: Dataset '$INPUT_FILE' not found!"
    exit 1
fi

echo "========================================"
echo "      TOP 5 MOST ACTIVE USERS"
echo "========================================"

# Pipeline explanation:
# 1. tail -n +2 : Skips the CSV header row
# 2. cut -d',' -f2 : Extracts the 2nd column (Assuming Username is column 2 based on the hint)
# 3. sort : Sorts the usernames alphabetically so identical ones are grouped
# 4. uniq -c : Counts the consecutive occurrences of each username
# 5. sort -nr : Sorts the counted list numerically (-n) in reverse/descending order (-r)
# 6. head -n 5 : Displays only the top 5 results

tail -n +2 "$INPUT_FILE" | cut -d',' -f2 | sort | uniq -c | sort -nr | head -n 5

echo "========================================"
