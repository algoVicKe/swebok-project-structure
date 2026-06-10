#!/usr/bin/env python3
"""
SWEBOK Chapter 3.2: Economics of Quality of Service Constraints - ROI Calculator

This script computes the Return on Investment (ROI) and Payback Period of requirements
based on estimated development costs and forecasted business value/cost savings.
"""

import sys
import json

def calculate_roi(development_cost, annual_savings, lifetime_years=3):
    """
    Computes ROI, Total Net Savings, and Payback Period.
    
    Formulae:
      Total Net Savings = (Annual Savings * Lifetime) - Dev Cost
      ROI % = (Total Net Savings / Dev Cost) * 100
      Payback Period (months) = (Dev Cost / Annual Savings) * 12
    """
    if development_cost <= 0:
        return {
            "error": "Development cost must be greater than zero."
        }
        
    total_benefits = annual_savings * lifetime_years
    net_savings = total_benefits - development_cost
    roi_percent = (net_savings / development_cost) * 100.0
    
    payback_months = (development_cost / annual_savings) * 12.0 if annual_savings > 0 else float('inf')
    
    return {
        "development_cost": round(development_cost, 2),
        "annual_savings": round(annual_savings, 2),
        "lifetime_years": lifetime_years,
        "net_savings": round(net_savings, 2),
        "roi_percent": round(roi_percent, 2),
        "payback_period_months": round(payback_months, 1) if payback_months != float('inf') else "Never"
    }

def main():
    # Example values: $15,000 dev cost, $8,000 annual savings over 3 years
    sample_inputs = {
        "development_cost": 15000.0,
        "annual_savings": 8000.0,
        "lifetime_years": 3
    }
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_inputs
        
    dev_cost = data.get("development_cost", 0.0)
    annual_savings = data.get("annual_savings", 0.0)
    lifetime = data.get("lifetime_years", 3)
    
    results = calculate_roi(dev_cost, annual_savings, lifetime)
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
