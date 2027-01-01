
import csv
import json
from pathlib import Path

from triager import triage_complaint

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "samples.json"
OUTPUT_FILE = BASE_DIR / "accuracy.csv"


def evaluate():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        samples = json.load(file)

    results = []
    correct_fields = 0
    total_fields = 0
    correct_records = 0

    for index, sample in enumerate(samples, start=1):
        complaint = sample["complaint"]
        expected = sample["expected"]

        print(f"\nEvaluating sample {index}/{len(samples)}...")

        try:
            actual = triage_complaint(complaint).model_dump()

            field_results = {}
            for field in ["equipment", "urgency", "hospital", "next_action"]:
                is_correct = (
                    str(actual[field]).strip().lower()
                    == str(expected[field]).strip().lower()
                )
                field_results[field] = "Correct" if is_correct else "Incorrect"

                correct_fields += int(is_correct)
                total_fields += 1

            record_correct = all(
                result == "Correct" for result in field_results.values()
            )
            correct_records += int(record_correct)

            results.append({
                "sample": index,
                "complaint": complaint,
                "expected": json.dumps(expected),
                "predicted": json.dumps(actual),
                **field_results,
                "record_accuracy": "Correct" if record_correct else "Incorrect",
            })

        except Exception as error:
            print(f"Sample {index} failed: {error}")

            total_fields += 4
            results.append({
                "sample": index,
                "complaint": complaint,
                "expected": json.dumps(expected),
                "predicted": "ERROR",
                "equipment": "Incorrect",
                "urgency": "Incorrect",
                "hospital": "Incorrect",
                "next_action": "Incorrect",
                "record_accuracy": "Incorrect",
            })

    overall_accuracy = (
        correct_fields / total_fields * 100 if total_fields else 0
    )

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "sample",
            "complaint",
            "expected",
            "predicted",
            "equipment",
            "urgency",
            "hospital",
            "next_action",
            "record_accuracy",
            "overall_accuracy_percent",
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for result in results:
            result["overall_accuracy_percent"] = round(overall_accuracy, 2)
            writer.writerow(result)

    print("\n========== EVALUATION SUMMARY ==========")
    print(f"Samples tested: {len(samples)}")
    print(f"Correct records: {correct_records}")
    print(f"Correct fields: {correct_fields}/{total_fields}")
    print(f"Overall field accuracy: {overall_accuracy:.2f}%")
    print(f"Results saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    evaluate()
