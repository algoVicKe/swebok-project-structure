#!/usr/bin/env python3
"""
SWEBOK Chapter 7.5: Measuring Requirements - Defect Density Calculator

This script computes the defect density of requirement specifications
and the code codebase to identify components with high risk.
Formula:
  Defect Density (Reqs) = Number of Defects / Number of Requirement Statements
  Defect Density (Code) = Number of Defects / KLOC (Thousand Lines of Code)
"""

import sys
import json

def calculate_defect_density(metrics_data):
    """
    Computes defect density for requirements and codebase.
    """
    requirements_defects = metrics_data.get("requirements_defects_count", 0)
    requirements_statements = metrics_data.get("total_requirements_count", 1)
    
    code_defects = metrics_data.get("code_defects_count", 0)
    total_lines_of_code = metrics_data.get("total_lines_of_code", 1000)
    
    kloc = total_lines_of_code / 1000.0
    
    req_density = requirements_defects / requirements_statements if requirements_statements > 0 else 0.0
    code_density = code_defects / kloc if kloc > 0 else 0.0
    
    return {
        "requirements_defect_density_per_statement": round(req_density, 3),
        "code_defect_density_per_kloc": round(code_density, 3),
        "parameters": {
            "requirements_defects": requirements_defects,
            "requirements_statements": requirements_statements,
            "code_defects": code_defects,
            "total_lines_of_code": total_lines_of_code,
            "kloc": kloc
        }
    }

def main():
    sample_metrics = {
        "requirements_defects_count": 8,
        "total_requirements_count": 40,
        "code_defects_count": 12,
        "total_lines_of_code": 3500
    }
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading input: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_metrics
        
    results = calculate_defect_density(data)
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
