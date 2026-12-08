import csv
from pathlib import Path


def export_report(results):

    report_folder = Path("reports")

    report_folder.mkdir(exist_ok=True)

    report_file = report_folder / "duplicate_report.csv"

    with open(report_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(["Duplicate Files"])

        for paths in results["duplicates"].values():

            for path in paths:
                writer.writerow([str(path)])

        writer.writerow([])
        writer.writerow(["Files Checked", results["files_checked"]])
        writer.writerow(["Scan Time", results["scan_time"]])

    return report_file