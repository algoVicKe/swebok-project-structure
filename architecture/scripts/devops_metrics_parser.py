#!/usr/bin/env python3
"""
SWEBOK Chapter 4.4: Architecture Metrics - DevOps DORA Performance Metric Parser

This script parses deployment logs and incident records to calculate DORA metrics:
  1. Deployment Frequency
  2. Lead Time for Changes
  3. Mean Time to Restore (MTTR)
  4. Change Failure Rate
"""

import sys
import json
from datetime import datetime

def calculate_dora(devops_data):
    """
    Computes DORA metric ratings based on inputs.
    """
    deployments = devops_data.get("deployments", [])
    incidents = devops_data.get("incidents", [])
    reporting_days = devops_data.get("reporting_period_days", 30)
    
    # 1. Deployment Frequency
    total_deploys = len(deployments)
    deploy_frequency_per_day = total_deploys / reporting_days if reporting_days > 0 else 0.0
    
    # Rating categories
    if deploy_frequency_per_day >= 1.0:
        freq_rating = "Elite (Multiple deploys per day)"
    elif deploy_frequency_per_day >= 0.14: # At least once a week
        freq_rating = "High"
    elif deploy_frequency_per_day >= 0.03: # At least once a month
        freq_rating = "Medium"
    else:
        freq_rating = "Low"
        
    # 2. Lead Time for Changes (average duration from commit to deployment in hours)
    lead_times = []
    for dep in deployments:
        if "commit_timestamp" in dep and "deploy_timestamp" in dep:
            commit_time = datetime.fromisoformat(dep["commit_timestamp"])
            deploy_time = datetime.fromisoformat(dep["deploy_timestamp"])
            lead_hours = (deploy_time - commit_time).total_seconds() / 3600.0
            lead_times.append(lead_hours)
            
    avg_lead_time_hours = sum(lead_times) / len(lead_times) if lead_times else 0.0
    
    if avg_lead_time_hours <= 1.0:
        lead_rating = "Elite (Under 1 hour)"
    elif avg_lead_time_hours <= 24.0:
        lead_rating = "High (Under 1 day)"
    elif avg_lead_time_hours <= 168.0:
        lead_rating = "Medium (Under 1 week)"
    else:
        lead_rating = "Low"
        
    # 3. Change Failure Rate & MTTR
    failed_deploys = sum(1 for dep in deployments if dep.get("failed_or_caused_incident", False))
    change_failure_rate = (failed_deploys / total_deploys * 100.0) if total_deploys > 0 else 0.0
    
    restore_durations = []
    for inc in incidents:
        if "incident_start" in inc and "incident_resolved" in inc:
            start = datetime.fromisoformat(inc["incident_start"])
            end = datetime.fromisoformat(inc["incident_resolved"])
            dur_hours = (end - start).total_seconds() / 3600.0
            restore_durations.append(dur_hours)
            
    mttr_hours = sum(restore_durations) / len(restore_durations) if restore_durations else 0.0
    
    return {
        "deployment_frequency": {
            "total_deployments": total_deploys,
            "deployments_per_day": round(deploy_frequency_per_day, 3),
            "performance_rating": freq_rating
        },
        "lead_time_for_changes": {
            "average_lead_time_hours": round(avg_lead_time_hours, 2),
            "performance_rating": lead_rating
        },
        "change_failure_rate_percent": round(change_failure_rate, 2),
        "mean_time_to_restore_hours": round(mttr_hours, 2)
    }

def main():
    # Sample logs
    sample_logs = {
        "reporting_period_days": 30,
        "deployments": [
            {
                "deploy_id": "DEP-01",
                "commit_timestamp": "2026-06-01T08:00:00",
                "deploy_timestamp": "2026-06-01T08:45:00", # 45 mins lead
                "failed_or_caused_incident": False
            },
            {
                "deploy_id": "DEP-02",
                "commit_timestamp": "2026-06-10T12:00:00",
                "deploy_timestamp": "2026-06-10T15:30:00", # 3.5 hours lead
                "failed_or_caused_incident": True
            }
        ],
        "incidents": [
            {
                "incident_id": "INC-101",
                "incident_start": "2026-06-10T15:30:00",
                "incident_resolved": "2026-06-10T16:15:00" # 45 mins restore duration
            }
        ]
    }
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading input log: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_logs
        
    metrics = calculate_dora(data)
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
