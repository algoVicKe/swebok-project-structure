#!/usr/bin/env python3
"""
SWEBOK Chapter 3.2.2: Architecture Synthesis - Design Space Explorer

This script models and evaluates architectural tradeoffs in a design space.
Given design variables (e.g. database type, replication factor, caching strategy),
it computes score ratings for performance, consistency, operational cost, and availability.
"""

import sys
import json

def explore_design_space(variables):
    """
    Computes scores for a given architectural design configuration.
    
    Variables:
      - db_type: "relational" or "nosql"
      - replication_factor: integer (1 to 5)
      - caching_enabled: boolean
      - read_write_ratio: float (e.g. 0.9 for read-heavy)
    """
    db_type = variables.get("db_type", "relational").lower()
    replication = variables.get("replication_factor", 1)
    caching = variables.get("caching_enabled", False)
    rw_ratio = variables.get("read_write_ratio", 0.8) # 80% reads, 20% writes
    
    # Base attributes
    performance = 5.0
    consistency = 5.0
    cost = 1.0 + (replication * 1.5)
    availability = 5.0
    
    # Cache impacts
    if caching:
        performance += 3.0 * rw_ratio   # Great for read-heavy workloads
        consistency -= 2.0              # Eventual consistency risk
        cost += 1.0                     # Cache cluster cost
        availability += 0.5             # Can read from cache if DB is down
        
    # Database impacts
    if db_type == "nosql":
        performance += 1.5
        consistency -= 2.5              # Eventual consistency by default
        availability += 1.0             # Horizontal scaling advantage
    elif db_type == "relational":
        consistency += 4.0              # Strict ACID transactions
        performance -= 0.5              # Schema overhead
        
    # Replication impacts
    if replication > 1:
        availability += min(3.0, replication * 0.8)
        cost += replication * 1.2
        if db_type == "relational":
            performance -= replication * 0.3 # Synchronous replication latency overhead
            
    # Constrain ratings to 1.0 - 10.0 scale
    clamp = lambda val: round(max(1.0, min(10.0, val)), 2)
    
    return {
        "metrics": {
            "performance_efficiency_score": clamp(performance),
            "data_consistency_score": clamp(consistency),
            "operational_cost_index": round(cost, 2),
            "availability_score": clamp(availability)
        },
        "conclusions": {
            "is_high_availability": availability >= 8.0,
            "is_strict_acid": consistency >= 8.0,
            "feasibility_status": "Highly Feasible" if cost <= 8.0 else "Expensive / High Overhead"
        }
    }

def main():
    # Example design configuration
    sample_config = {
        "db_type": "relational",
        "replication_factor": 3,
        "caching_enabled": True,
        "read_write_ratio": 0.9
    }
    
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Error reading configuration: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        data = sample_config
        
    analysis = explore_design_space(data)
    print(json.dumps(analysis, indent=2))

if __name__ == "__main__":
    main()
