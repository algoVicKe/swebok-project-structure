#!/usr/bin/env python3
"""
SWEBOK Chapter 6.2 & 6.3: Functional Size Measurement (FSM) Analyzer

This script estimates the functional size of a system in Function Points (FP)
based on simplified IFPUG (International Function Point Users Group) rules.
It categorizes components into Internal Logical Files (ILF), External Interface Files (EIF),
External Inputs (EI), External Outputs (EO), and External Inquiries (EQ).
"""

import sys
import json

# Standard simplified weights for Function Point Complexity (Low, Average, High)
FPM_WEIGHTS = {
    "ILF": {"low": 7, "average": 10, "high": 15},
    "EIF": {"low": 5, "average": 7, "high": 10},
    "EI":  {"low": 3, "average": 4, "high": 6},
    "EO":  {"low": 4, "average": 5, "high": 7},
    "EQ":  {"low": 3, "average": 4, "high": 6}
}

def analyze_functional_size(components):
    """
    Computes unadjusted function points for a list of system components.
    
    Each component is expected to have:
      - id (e.g. "ILF-01")
      - type (one of ILF, EIF, EI, EO, EQ)
      - complexity (low, average, high)
    """
    total_fp = 0
    detailed_results = []
    
    for comp in components:
        comp_type = comp["type"].upper()
        complexity = comp.get("complexity", "average").lower()
        
        if comp_type not in FPM_WEIGHTS:
            continue
            
        weight = FPM_WEIGHTS[comp_type].get(complexity, FPM_WEIGHTS[comp_type]["average"])
        total_fp += weight
        
        detailed_results.append({
            "id": comp["id"],
            "type": comp_type,
            "complexity": complexity,
            "function_points": weight
        })
        
    return {
        "unadjusted_function_points": total_fp,
        "components_count": len(detailed_results),
        "breakdown": detailed_results
    }

def main():
    # Sample system components
    sample_components = [
        {"id": "ILF-UserAccounts", "type": "ILF", "complexity": "average"}, # Database user table
        {"id": "EIF-PaymentGateway", "type": "EIF", "complexity": "high"},  # External payment API
        {"id": "EI-RegisterForm", "type": "EI", "complexity": "low"},       # User registration input
        {"id": "EO-InvoicePDF", "type": "EO", "complexity": "average"},     # Generated PDF Invoice
        {"id": "EQ-CheckBalance", "type": "EQ", "complexity": "low"}        # Read balance inquiry
    ]
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading input: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_components
        
    results = analyze_functional_size(data)
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
