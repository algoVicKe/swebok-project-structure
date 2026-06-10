#!/usr/bin/env python3
"""
SWEBOK Chapter 3.2: Economics of Quality of Service Constraints - Break-Even Analysis

This script computes the break-even point where business value matches the cost of
improving QoS levels. This helps select the most cost-effective performance target.
"""

import sys
import json

def analyze_breakeven(qos_levels):
    """
    Finds the optimal QoS level by maximizing the gap between value and cost.
    Each QoS level should contain:
      - label (e.g. "99% availability")
      - business_value (estimated financial value generated)
      - implementation_cost (cost to achieve this performance level)
    """
    best_level = None
    max_gap = -1.0
    
    results = []
    
    for level in qos_levels:
        val = level["business_value"]
        cost = level["implementation_cost"]
        net_benefit = val - cost
        breakeven = val >= cost
        
        level_report = {
            "label": level["label"],
            "business_value": val,
            "implementation_cost": cost,
            "net_benefit": net_benefit,
            "breakeven_achieved": breakeven
        }
        results.append(level_report)
        
        # Maximize the value-cost gap
        if breakeven and net_benefit > max_gap:
            max_gap = net_benefit
            best_level = level["label"]
            
    return {
        "analysis": results,
        "optimal_qos_target": best_level,
        "maximum_net_benefit": max_gap
    }

def main():
    # Example QoS levels for latency improvements
    sample_qos_levels = [
        {"label": "Level 1: 500ms p95 latency", "business_value": 10000.0, "implementation_cost": 2000.0},
        {"label": "Level 2: 200ms p95 latency", "business_value": 25000.0, "implementation_cost": 5000.0},
        {"label": "Level 3: 50ms p95 latency", "business_value": 30000.0, "implementation_cost": 15000.0},
        {"label": "Level 4: 5ms p95 latency", "business_value": 32000.0, "implementation_cost": 35000.0} # Cost exceeds value
    ]
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading input: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_qos_levels
        
    analysis = analyze_breakeven(data)
    print(json.dumps(analysis, indent=2))

if __name__ == "__main__":
    main()
