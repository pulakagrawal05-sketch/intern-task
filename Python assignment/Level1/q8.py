import csv

def safe_read(path):
    rows = []
    skipped_rows = 0
    file = None

    try:
        file = open(path, "r", newline="", encoding="utf-8")

        reader = csv.DictReader(
            file,
            restkey="_extra_fields",
            restval=None,
            strict=True
        )

        if reader.fieldnames is None:
            raise csv.Error("CSV file is empty or has no header.")

        while True:
            try:
                row = next(reader)

            except StopIteration:
                break

            except csv.Error as error:
                skipped_rows += 1
                print(f"Skipping malformed row: {error}")
                continue

            try:
                # Check for extra or missing columns
                if "_extra_fields" in row:
                    raise ValueError("Too many columns")

                if any(value is None for value in row.values()):
                    raise ValueError("Missing column value")

                rows.append(row)

            except (ValueError, TypeError) as error:
                skipped_rows += 1
                print(f"Skipping invalid row: {error}")

    except FileNotFoundError:
        print(f"Error: File '{path}' does not exist.")

    except (PermissionError, UnicodeDecodeError, OSError, csv.Error) as error:
        print(f"Error reading '{path}': {error}")

    finally:
        if file is not None:
            file.close()

        print("\nReading Summary")
        print("----------------------")
        print("Valid rows:", len(rows))
        print("Skipped rows:", skipped_rows)

    return rows


# Calling the function
data = safe_read("train.csv")

print("\nFirst 3 valid rows:")
for row in data[:3]:
    print(row)
