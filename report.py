import json
from datetime import datetime

def print_report(report):
    print("\n📊 FILE ANALYSIS REPORT")
    print("-" * 30)
    print(f"File: {report['file_name']}")
    print(f"Size: {report['size_kb']} KB")
    print(f"Lines: {report['total_lines']}")
    print(f"Words: {report['total_words']}")
    print("Most common words:")

    for word, count in report["most_common_words"]:
        print(f"  - {word}: {count}")

    print(f"Analysis time: {report['analysis_time_seconds']}s\n")

def save_report_json(report, output_file=None):
    if not output_file:
        output_file = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"✅ Report saved as {output_file}")
