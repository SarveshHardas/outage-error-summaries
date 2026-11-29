# Error Page Finder / Log Grouper

A toolset for analyzing and grouping error log entries from outage logs. This project helps identify patterns in large volumes of error data by page, error code, or timestamp.

## Project Structure

```
error-page-finder/
├── README.md                       # Project documentation
├── requirements.txt                # Python dependencies
├── gitignore (optional)
├── samples/                        # Sample data for testing
│   └── sample_logs.csv.template
└── log_grouper/                    # Main package
    ├── __init__.py                # Package init
    ├── core.py                    # LogEntry model
    ├── parser.py                  # CSV parser
    ├── grouper.py                 # Grouping logic
    ├── output.py                  # Output formatters
    └── __main__.py                # CLI entry point
```

## Quick Start

1. **Install dependencies** (if any needed):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the tool**:
   ```bash
   python -m log_grouper <your_logs.csv> --group-by error_code
   ```

## Usage Examples

### Group by Error Code (Default)
```bash
python -m log_grouper "Replayed Outage Error Logs.csv" --group-by error_code
```

### Group by Page URL
```bash
python -m log_grouper "Replayed Outage Error Logs.csv" --group-by page
```

### Export to JSON
```bash
python -m log_grouper "Replayed Outage Error Logs.csv" --group-by error_code --output results.json
```

## Expected Input Format

The tool expects a CSV file with the following columns:

| timestamp | page | error_code | message | source (optional) |
|-----------|------|------------|---------|-------------------|

Example:
```csv
timestamp,page,error_code,message,source
2026-11-29T10:15:00,/api/users,ERR500,Connection timeout,server_1
2026-11-29T10:15:30,/api/orders,ERR404,Resource not found,server_1
```

## Technologies Used

- Python 3.8+ (standard library only - no external dependencies required)
- dataclasses for clean data modeling
- argparse for CLI
- JSON for structured output
- CSV for log input parsing

## Development

Run tests (if added later):
```bash
pytest test/
```

Format code:
```bash
black log_grouper/
isort log_grouper/
```

## License

MIT License

🤖 Generated with [Claude Code](https://claude.com/claude-code)
