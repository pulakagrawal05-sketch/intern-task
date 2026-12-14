import csv
import json

# Initialize statistics
stats = {
    "male": {"passengers": 0, "survivors": 0},
    "female": {"passengers": 0, "survivors": 0}
}

# Open the input file and create the output CSV file
with open("train.csv", "r", newline="", encoding="utf-8") as infile, \
     open("survivors.csv", "w", newline="", encoding="utf-8") as outfile:

    reader = csv.DictReader(infile)

    # Define columns for the output file
    fieldnames = ["Name", "Sex", "Age"]

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)

    # Write the header
    writer.writeheader()

    # Process every passenger
    for row in reader:

        sex = row["Sex"].strip().lower()
        survived = int(row["Survived"])

        # Count passengers
        stats[sex]["passengers"] += 1

        if survived == 1:
            stats[sex]["survivors"] += 1

            # Write only survivors to survivors.csv
            writer.writerow({
                "Name": row["Name"],
                "Sex": row["Sex"],
                "Age": row["Age"]
            })

# Calculate survival rates
for sex in stats:
    passengers = stats[sex]["passengers"]
    survivors = stats[sex]["survivors"]

    stats[sex]["survival_rate"] = round(
        (survivors / passengers) * 100, 2
    )

# Write statistics to summary.json
with open("summary.json", "w", encoding="utf-8") as jsonfile:
    json.dump(stats, jsonfile, indent=4)

print("Files created successfully!")
print("1. survivors.csv")
print("2. summary.json")
