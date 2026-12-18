
import csv

filename = r"C:\github\MiniProject\CSV Analyzer\StudentsPerformance.csv"
try:
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if not rows:
        print("CSV file is empty.")

    else:
        print("\n☆* CSV DATA ANALYZER *☆")

        print("Total Rows:", len(rows))
        print("Columns:", list(rows[0].keys()))

        for column in rows[0].keys():
            values = []

            for row in rows:
                try:
                    values.append(float(row[column]))
                except (ValueError, TypeError):
                    pass

            if values:
                print("\nColumn:", column)
                print("Average:", round(sum(values) / len(values), 2))
                print("Minimum:", min(values))
                print("Maximum:", max(values))

except FileNotFoundError:
    print("CSV file not found!")

except Exception as e:
    print("Error:", e)
