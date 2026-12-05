#!/usr/bin/env python3
"""
Process outage error logs to generate summary statistics.
Filters ERROR/FATAL severity, groups by service within each outage_id,
and outputs first occurrence details per service per outage.

Columns generated: outage_id, service, count, first_error_time, message
"""

import csv
from collections import defaultdict

# File paths (relative to this directory)
INPUT_FILE = "Replayed Outage Error Logs (Six Outages).csv"
OUTPUT_FILE = "outage_summary.csv"

def main():
    """Process CSV and generate summary."""
    # Dictionary: outage_id -> {service: [(timestamp, message), ...]}
    outage_data = defaultdict(lambda: defaultdict(list))
    
    # Read and filter logs with ERROR or FATAL severity
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Filter by severity (ERROR or FATAL)
            severity = row.get('severity', '').strip().upper()
            if severity in ('ERROR', 'FATAL'):
                outage_id = row['outage_id'].strip()
                service = row['service'].strip()
                timestamp = row['timestamp'].strip()
                message = row['message'].strip()
                
                outage_data[outage_id][service].append((timestamp, message))
    
    # Process each outage separately
    summary_rows = []
    
    for outage_id in sorted(outage_data.keys()):
        services = outage_data[outage_id]
        
        # Process each service within this outage
        for service, entries in services.items():
            # Sort by timestamp (first come first serve)
            entries.sort(key=lambda x: x[0])
            
            if not entries:
                continue
            
            # First error time (first element after sorting)
            first_error_time = entries[0][0]
            
            # Get the first error message
            first_message = entries[0][1]
            
            # Count of ERROR/FATAL logs for this service in this outage
            count = len(entries)
            
            summary_rows.append({
                'outage_id': outage_id,
                'service': service,
                'count': count,
                'first_error_time': first_error_time,
                'message': first_message
            })
    
    # Write output CSV with columns: outage_id, service, count, first_error_time, message
    fieldnames = ['outage_id', 'service', 'count', 'first_error_time', 'message']
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        
        # Sort by outage_id, then by service
        for row in summary_rows:
            writer.writerow({
                'outage_id': row['outage_id'],
                'service': row['service'],
                'count': row['count'],
                'first_error_time': row['first_error_time'],
                'message': row['message']
            })
    
    print(f"Summary written to {OUTPUT_FILE}")
    print(f"Total summary rows: {len(summary_rows)}")

if __name__ == "__main__":
    main()
