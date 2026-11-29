"""
Main entry point for the log grouper script.
"""

import argparse
from datetime import datetime
from typing import List, Optional

from .parser import CSVLogParser
from .grouper import LogGrouper
from .output import TextOutput, ConsoleOutput


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Group log entries by error code, page, or timestamp",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )

    parser.add_argument(
        "input_file",
        type=str,
        help="Path to CSV file containing log entries"
    )

    parser.add_argument(
        "--group-by", "-g",
        choices=["error_code", "page", "timestamp"],
        default="error_code",
        help="Criterion to group by (default: error_code)"
    )

    parser.add_argument(
        "--output", "-o",
        type=str,
        help="Output file path (optional)"
    )

    parser.add_argument(
        "--format", "-f",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)"
    )

    return parser.parse_args()


def load_log_entries(filepath: str) -> List[dict]:
    """Load log entries from a CSV file."""
    parser = CSVLogParser()
    count = parser.parse_file(filepath)
    print(f"Loaded {count} log entries from {filepath}")
    return parser.get_entries()


def process_logs(entries: List[dict], group_by: str) -> LogGrouper:
    """Process log entries and group them by specified criterion."""
    grouper = LogGrouper(group_by=group_by)

    for entry_data in entries:
        from .core import LogEntry
        entry = LogEntry.from_dict(entry_data)
        grouper.add_entry(entry)

    return grouper


def main():
    """Main function."""
    args = parse_args()

    # Load and process logs
    entries = load_log_entries(args.input_file)
    grouper = process_logs(entries, args.group_by)

    # Get grouping results
    group_data = grouper.get_groups()
    counts = grouper.count_by_criteria()

    # Create output formatter
    output = TextOutput() if args.format == "text" else ConsoleOutput()

    # Print summary
    total = sum(counts.values())
    output.print_summary(counts, total)

    # Detailed breakdown
    output.print_group_details(group_data)

    # Export to file if requested
    if args.output:
        from .output import JSONOutput
        json_exporter = JSONOutput()

        if args.format == "json":
            json_exporter.export_json(group_data, args.output)
            print(f"\nJSON export saved to {args.output}")
        else:
            # CSV export
            output_format = "text"
            report_gen = ReportGenerator()
            csv_report = report_gen.generate_report(
                group_data,
                output_format="csv"
            )

            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(csv_report)
            print(f"\nCSV export saved to {args.output}")


if __name__ == "__main__":
    main()
