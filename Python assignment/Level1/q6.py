import csv

stats = {
    "male": {"passengers": 0, "survivors": 0},
    "female": {"passengers": 0, "survivors": 0}
}

with open("train.csv", "r", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        sex = row["Sex"].strip().lower()
        survived = int(row["Survived"])
        stats[sex]["passengers"] += 1
        stats[sex]["survivors"] += survived
    for sex, values in stats.items():
        values["survival_rate"] = values["survivors"] / values["passengers"] if values["passengers"] else 0

for gender, data in stats.items():
    print(f"Sex: {gender.capitalize()}")
    print(f"Total Passengers: {data['passengers']}")
    print(f"Survivors: {data['survivors']}")
    print(f"Survival Rate: {data['survival_rate']:.2f}%")