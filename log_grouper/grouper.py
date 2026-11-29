"""
Log grouping modules for aggregating and organizing log entries.
"""

from collections import defaultdict
from datetime import datetime
from typing import Dict, List, Optional

from .core import LogEntry


class LogGrouper:
    """Groups log entries by various criteria."""

    def __init__(self, group_by: str = "error_code"):
        """
        Initialize the grouper.

        Args:
            group_by: Criterion to group by ("error_code", "page", or "timestamp")
        """
        self.group_by = group_by
        self.groups: Dict[str, List[LogEntry]] = defaultdict(list)
        self.global_count = 0

    def add_entry(self, entry: LogEntry) -> int:
        """Add a log entry to the appropriate group. Returns total count."""
        self.global_count += 1
        key = getattr(entry, self.group_by)
        self.groups[key].append(entry)
        return self.global_count

    def add_entries(self, entries: List[LogEntry]) -> int:
        """Add multiple log entries. Returns total count."""
        for entry in entries:
            self.add_entry(entry)
        return self.global_count

    def get_groups(self) -> Dict[str, List[LogEntry]]:
        """Return all grouped entries."""
        return dict(self.groups)

    def group_by_page(self) -> "LogGrouper":
        """Set grouping criterion to page."""
        self.group_by = "page"
        # Re-group existing entries
        new_groups = defaultdict(list)
        for key, value in self.groups.items():
            for entry in value:
                new_groups[entry.page].append(entry)
        self.groups = new_groups
        return self

    def group_by_error_code(self) -> "LogGrouper":
        """Set grouping criterion to error code."""
        self.group_by = "error_code"
        # Re-group existing entries
        new_groups = defaultdict(list)
        for key, value in self.groups.items():
            for entry in value:
                new_groups[entry.error_code].append(entry)
        self.groups = new_groups
        return self

    def group_by_timestamp(self) -> "LogGrouper":
        """Set grouping criterion to timestamp (hourly)."""
        self.group_by = "timestamp"
        # Re-group existing entries by hour
        new_groups = defaultdict(list)
        for key, value in self.groups.items():
            for entry in value:
                bucket_key = entry.timestamp.strftime("%Y-%m-%d %H")
                new_groups[bucket_key].append(entry)
        self.groups = new_groups
        return self

    def get_group(self, key: str) -> List[LogEntry]:
        """Get entries in a specific group."""
        return self.groups.get(key, [])

    def count_by_criteria(self) -> Dict[str, int]:
        """Count entries grouped by criterion."""
        counts = {}
        for key, value in self.groups.items():
            counts[key] = len(value)
        return counts
