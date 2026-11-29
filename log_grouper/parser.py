"""
Log parser modules for handling various log formats.
"""

import csv
from typing import List, Dict


class CSVLogParser:
    """Parser for CSV log files with structured error data."""

    def __init__(self):
        self.entries: List[Dict] = []

    def parse_file(self, filepath: str) -> int:
        """Parse a CSV log file and return number of entries."""
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            count = 0
            for row in reader:
                self.entries.append(row)
                count += 1
        return count

    def parse_string(self, content: str) -> int:
        """Parse CSV content string and return number of entries."""
        self.entries = []
        reader = csv.DictReader(content.splitlines())
        for row in reader:
            self.entries.append(row)
        return len(self.entries)

    def get_entries(self) -> List[Dict]:
        """Return all parsed entries."""
        return self.entries


class LogParserBase:
    """Base class for custom log parsers."""

    def parse(self, content: str) -> List[Dict]:
        """Parse log content and return list of dictionaries."""
        raise NotImplementedError
