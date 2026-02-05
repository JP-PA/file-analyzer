import argparse
from analyzer import analyze_file
from report import print_report, save_report_json

def main():
    parser = argparse.ArgumentParser(
        description="Analyze a text file and generate a report"
    )
    parser.add_argument("file_path", help="Path to the file to analyze")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Save report as JSON file"
    )

    args = parser.parse_args()
    report = analyze_file(args.file_path)

    print_report(report)

    if args.json:
        save_report_json(report)

if __name__ == "__main__":
    main()
