# Log Grouper

A Python tool for grouping and analyzing error log entries by page, error code, or timestamp. Useful for identifying patterns in large volumes of log data.

## Project Structure

```
error-page-finder/
├── log_grouper/                  # Main package directory
│   ├── __init__.py              # Package initialization
│   ├── core.py                   # LogEntry dataclass and utilities
│   ├── parser.py                 # CSVLogParser for reading logs
│   ├── grouper.py               # LogGrouper class for aggregation
│   ├── output.py                 # TextOutput, JSONOutput, ConsoleOutput
│   └── __main__.py              # CLI entry point
├── README.md                     # This file
├── requirements.txt              # Python dependencies
└── Replayed Outage Error Logs (Six Outages).csv  # Sample data
```

## Installation

Install the package:

```bash
pip install -e .
```

Or add to `requirements.txt`:

```txt
# log-grouper dependencies
python >=3.8
```

## Usage

### Command Line

Run directly from the command line:

```bash
python -m log_grouper <input_file> --group-by <criterion> [--output <file>]
```

Examples:

```bash
# Group by error code (default)
python -m log_grouper "Replayed Outage Error Logs.csv" --group-by error_code

# Group by page
python -m log_grouper "Replayed Outage Error Logs.csv" --group-by page

# Export to JSON file
python -m log_grouper "Replayed Outage Error Logs.csv" --group-by error_code --output results.json
```

### Python API

```python
from log_grouper.parser import CSVLogParser
from log_grouper.grouper import LogGrouper
from log_grouper.core import LogEntry

# Parse a CSV file
parser = CSVLogParser()
parser.parse_file("logs.csv")
entries = parser.get_entries()

# Create grouper and process entries
grouper = LogGrouper(group_by="error_code")
for entry_data in entries:
    entry = LogEntry.from_dict(entry_data)
    grouper.add_entry(entry)

# Get grouped results
group_data = grouper.get_groups()
counts = grouper.count_by_criteria()

# Print summary
grouper.print_summary(counts)
```

## Sample Input Format (CSV)

The tool expects CSV files with the following columns:

| timestamp | page | error_code | message | source (optional) |
|-----------|------|------------|---------|-------------------|
| 2026-11-29T10:15:00 | /api/users | ERR500 | Connection timeout | server_1 |
| 2026-11-29T10:15:30 | /api/orders | ERR404 | Resource not found | server_1 |

## Features

- **Multiple grouping criteria**: Group by error code, page URL, or timestamp hour
- **CSV parsing**: Built-in support for structured CSV log files
- **Summary statistics**: Count and percentage breakdown by group
- **JSON export**: Save grouped data as JSON for further analysis
- **Console output**: Formatted text with visual progress bars

## License

MIT License
