# export_solutions.py
import csv
from main import app
from app.models import db, DiseaseSolution

with app.app_context():
    solutions = DiseaseSolution.query.all()

    # CSV file path
    csv_file = "disease_solutions.csv"

    # CSV headers
    headers = ["class_name", "crop", "disease", "cause", "treatment", "prevention"]

    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)

        for s in solutions:
            writer.writerow([
                s.class_name,
                s.crop,
                s.disease,
                s.cause,
                s.treatment,
                s.prevention
            ])

    print(f"✅ CSV exported successfully to {csv_file}")
