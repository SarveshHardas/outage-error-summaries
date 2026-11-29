"""
Output modules for formatting and exporting grouped log data.
"""

import json
from typing import Dict, List, Optional


class TextOutput:
    """Text-based output formatter."""

    def print_summary(self, group_data: Dict[str, int], total: int) -> None:
        """Print summary of grouped data to console."""
        print(f"\n{'='*60}")
        print(f"LOG GROUPING SUMMARY")
        print(f"{'='*60}")
        print(f"Total entries: {total:,}")

        if group_data:
            print(f"\nEntries by Error Code:")
            print("-" * 40)
            for code, count in sorted(group_data.items()):
                pct = (count / total * 100) if total > 0 else 0
                bar = "█" * int(count / total * 40)
                print(f"  {code:20} | {count:6:,} ({p5:.1f}%) | {bar}")
        print("=" * 60)

    def print_group_details(self, group_data: Dict[str, List]) -> None:
        """Print detailed breakdown of each group."""
        for key, entries in sorted(group_data.items(), key=lambda x: len(x[1]), reverse=True):
            print(f"\n[{key}]")
            for entry in entries:
                print(f"  - {entry.message} ({entry.page})")


class JSONOutput:
    """JSON output formatter."""

    def export_json(self, group_data: Dict[str, List], filepath: str) -> None:
        """Export grouped data to JSON file."""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({k: [e.to_dict() for e in v] for k, v in group_data.items()},
                     f, indent=2)

    def export_json_string(self, group_data: Dict[str, List]) -> str:
        """Export grouped data to JSON string."""
        return json.dumps({k: [e.to_dict() for e in v] for k, v in group_data.items()}, indent=2)


class ConsoleOutput:
    """Console-based output formatter with color support."""

    COLORS = {
        "GREEN": "\033[92m",
        "RED": "\033[91m",
        "BLUE": "\033[94m",
        "CYAN": "\033[96m",
        "RESET": "\033[0m",
    }

    def print_header(self, text: str) -> None:
        """Print colored header."""
        print(f"{self.COLORS['CYAN']}{'='*60}{self.COLORS['RESET']}")
        print(f"{self.COLORS['GREEN']}{text}{self.COLORS['RESET']}")
        print(f"{self.COLORS['CYAN']}{'='*60}{self.COLORS['RESET']}")

    def print_section(self, title: str, content: str) -> None:
        """Print section with title and content."""
        self.print_header(title)
        for line in content.split('\n'):
            print(f"{self.COLORS['BLUE']}> {line}{self.COLORS['RESET']}")

    def print_entry(self, entry: Dict) -> None:
        """Print a log entry with formatting."""
        timestamp = entry.get("timestamp", "N/A")
        page = entry.get("page", "N/A")
        error_code = entry.get("error_code", "N/A")
        message = entry.get("message", "N/A")

        print(f"  [{timestamp}] {error_code:12} | Page: {page:10} | {message}")


class ReportGenerator:
    """Generates various report formats."""

    def generate_report(self, group_data: Dict[str, List], output_format: str = "text") -> Optional[str]:
        """Generate a report in specified format."""
        if output_format == "json":
            return JSONOutput().export_json_string(group_data)
        elif output_format == "csv":
            return self._generate_csv(group_data)
        else:
            return None

    def _generate_csv(self, group_data: Dict[str, List]) -> str:
        """Generate CSV representation of grouped data."""
        import csv
        from io import StringIO

        output = StringIO()
        writer = csv.writer(output)

        # Header for each group
        for group_key in sorted(group_data.keys()):
            writer.writerow([group_key])
            for entry in group_data[group_key]:
                writer.writerow([
                    entry.timestamp.isoformat(),
                    entry.page,
                    entry.error_code,
                    entry.message,
                ])

        return output.getvalue()
