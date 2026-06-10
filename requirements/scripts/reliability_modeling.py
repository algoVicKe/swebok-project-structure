#!/usr/bin/env python3
"""
SWEBOK Chapter 1.7: Quality of Service (QoS) Constraints - Reliability Modeling Script

This script calculates system reliability metrics such as MTBF (Mean Time Between Failures),
MTTR (Mean Time to Restore), and overall availability based on incident records.
It is standard-compliant and can be integrated into system health dashboards.
"""

import sys
import json
from datetime import datetime

def calculate_reliability(incidents_data):
    """
    Computes MTBF, MTTR, and availability percentage.
    
    Formulae:
      Availability = (Total Time - Downtime) / Total Time * 100
      MTBF = (Total Operating Time - Downtime) / Number of Failures
      MTTR = Total Downtime / Number of Failures
    """
    total_operating_hours = incidents_data.get("reporting_period_hours", 720) # 30 days default
    incidents = incidents_data.get("incidents", [])
    
    if not incidents:
        return {
            "mtbf_hours": total_operating_hours,
            "mttr_hours": 0.0,
            "availability_percent": 100.0,
            "failures_count": 0
        }
        
    total_downtime_hours = 0.0
    for incident in incidents:
        start = datetime.fromisoformat(incident["downtime_start"])
        end = datetime.fromisoformat(incident["downtime_end"])
        duration = (end - start).total_seconds() / 3600.0
        total_downtime_hours += duration
        
    failures_count = len(incidents)
    
    # Avoid division by zero
    mttr = total_downtime_hours / failures_count if failures_count > 0 else 0.0
    uptime = total_operating_hours - total_downtime_hours
    mtbf = uptime / failures_count if failures_count > 0 else total_operating_hours
    
    availability = (uptime / total_operating_hours) * 100.0
    
    return {
        "mtbf_hours": round(mtbf, 2),
        "mttr_hours": round(mttr, 2),
        "availability_percent": round(availability, 4),
        "failures_count": failures_count
    }

def main():
    # Example input data
    sample_data = {
        "reporting_period_hours": 720,
        "incidents": [
            {
                "incident_id": "INC-001",
                "downtime_start": "2026-06-01T10:00:00",
                "downtime_end": "2026-06-01T10:30:00" # 30 mins
            },
            {
                "incident_id": "INC-002",
                "downtime_start": "2026-06-15T14:00:00",
                "downtime_end": "2026-06-15T15:00:00" # 60 mins
            }
        ]
    }
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading input file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_data

    metrics = calculate_reliability(data)
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
