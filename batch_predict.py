"""
batch_predict.py
Run RetinaVision AI inference on every image in a folder and write results to CSV.

Usage:
    python batch_predict.py --input_dir path/to/images --output_csv results.csv
"""

import os
import argparse
import csv
from datetime import datetime

from model import main as run_inference, classes  # reuses your existing model.py

VALID_EXTENSIONS = (".png", ".jpg", ".jpeg")


def batch_predict(input_dir, output_csv):
    image_files = [
        f for f in sorted(os.listdir(input_dir))
        if f.lower().endswith(VALID_EXTENSIONS)
    ]

    if not image_files:
        print(f"No images found in {input_dir}")
        return

    results = []
    for i, filename in enumerate(image_files, 1):
        filepath = os.path.join(input_dir, filename)
        print(f"[{i}/{len(image_files)}] Processing {filename}...")
        try:
            value, predicted_class, confidence, probabilities, recommendation = run_inference(filepath)
            row = {
                "filename": filename,
                "predicted_class": predicted_class,
                "confidence_percent": round(confidence, 2),
                "recommendation": recommendation,
            }
            for cls_name, prob in zip(classes, probabilities):
                row[f"prob_{cls_name.replace(' ', '_')}"] = round(prob, 2)
            results.append(row)
        except Exception as e:
            print(f"  Skipped {filename}: {e}")
            results.append({"filename": filename, "predicted_class": "ERROR", "confidence_percent": "", "recommendation": str(e)})

    fieldnames = ["filename", "predicted_class", "confidence_percent", "recommendation"] + \
                 [f"prob_{c.replace(' ', '_')}" for c in classes]

    with open(output_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in results:
            writer.writerow(row)

    print(f"\nDone. {len(results)} images processed. Results saved to {output_csv}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="RetinaVision AI Batch Screening Utility")
    parser.add_argument("--input_dir", required=True, help="Folder containing retina images")
    parser.add_argument(
        "--output_csv",
        default=f"batch_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        help="Path to output CSV file"
    )
    args = parser.parse_args()
    batch_predict(args.input_dir, args.output_csv)
