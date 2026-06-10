#!/usr/bin/env python3
"""
SWEBOK Chapter 7.2: Requirements Prioritization - Weighted Shortest Job First (WSJF)

This script calculates the Weighted Shortest Job First (WSJF) priority index
for a list of features or requirements to help prioritize backlog items.
WSJF is standard in Scaled Agile Framework (SAFe) and modern agile processes.
"""

import sys
import json

def calculate_wsjf(backlog_items):
    """
    Computes WSJF for each backlog item.
    
    Formula:
      Cost of Delay (CoD) = User-Business Value + Time Criticality + Risk Reduction / Opportunity Enablement
      WSJF Score = Cost of Delay / Job Size (Effort)
    """
    prioritized_items = []
    
    for item in backlog_items:
        user_value = item.get("user_business_value", 1)
        time_criticality = item.get("time_criticality", 1)
        risk_reduction = item.get("risk_reduction_or_opportunity_enablement", 1)
        job_size = item.get("job_size_effort", 1)
        
        # Calculate Cost of Delay
        cod = user_value + time_criticality + risk_reduction
        
        # WSJF Score
        wsjf_score = cod / job_size if job_size > 0 else float('inf')
        
        item_with_score = {
            "req_id": item["req_id"],
            "title": item["title"],
            "cost_of_delay": cod,
            "job_size_effort": job_size,
            "wsjf_score": round(wsjf_score, 2)
        }
        prioritized_items.append(item_with_score)
        
    # Sort items by WSJF score descending (highest priority first)
    prioritized_items.sort(key=lambda x: x["wsjf_score"], reverse=True)
    return prioritized_items

def main():
    # Sample backlog items with Fibonacci ratings (1 to 21)
    sample_backlog = [
        {
            "req_id": "REQ-001",
            "title": "OAuth2 Authentication Integration",
            "user_business_value": 8,
            "time_criticality": 5,
            "risk_reduction_or_opportunity_enablement": 8,
            "job_size_effort": 3
        },
        {
            "req_id": "REQ-002",
            "title": "PDF Compression Algorithm Improvement",
            "user_business_value": 3,
            "time_criticality": 2,
            "risk_reduction_or_opportunity_enablement": 2,
            "job_size_effort": 5
        },
        {
            "req_id": "REQ-003",
            "title": "PCI-DSS Compliance Hardening",
            "user_business_value": 13,
            "time_criticality": 8,
            "risk_reduction_or_opportunity_enablement": 13,
            "job_size_effort": 8
        }
    ]
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading input: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_backlog
        
    results = calculate_wsjf(data)
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
