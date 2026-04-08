# src/report_writer.py
import os
from datetime import datetime

def print_report(report: str) -> None:
    """
    Prints the report to the console."""
    print(f"Report:\n{report}")

def save_report(report: str, source_path: str) -> None:
    """
    Saves the report to the specified directory - reports/.
    The file name should contain date and timestamp to ensure uniqueness. So if the file "code.py" is reviewed multiple times it does not overwrite earlier reviews.
    If the target path does not exist, it should create it.
    """
    # Save the report to the specified directory - reports/.
    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if os.path.isdir(source_path):
        base_name = os.path.basename(os.path.normpath(source_path))
    else:
        base_name = os.path.splitext(os.path.basename(source_path))[0]

    report_filename = base_name + f"_report_{timestamp}.txt"
    report_path = os.path.join("reports", report_filename)

    with open(report_path, 'w', encoding='utf-8') as file:
        file.write(report)