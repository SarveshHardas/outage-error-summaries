"""
Core modules for log grouping functionality.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class LogEntry:
    """Represents a single log entry."""
    timestamp: datetime
    page: str
    error_code: str
    message: str
    source: Optional[str] = None

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "timestamp": self.timestamp.isoformat(),
            "page": self.page,
            "error_code": self.error_code,
            "message": self.message,
            "source": self.source,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "LogEntry":
        """Create a LogEntry from dictionary."""
        return cls(
            timestamp=datetime.fromisoformat(data["timestamp"]),
            page=data["page"],
            error_code=data["error_code"],
            message=data["message"],
            source=data.get("source"),
        )
