#!/usr/bin/env python3
"""
SWEBOK Chapter 3.4: Architecting in the Large - Architecture Conformance Checker

This static analysis script parses Python imports recursively and checks them against
defined architectural boundary rules to prevent layer violations (e.g. business services
importing presentation API controllers, or database models importing routers).
"""

import os
import ast
import sys
import json

# Define layered architecture rules: {source_layer: [list_of_forbidden_import_substrings]}
DEFAULT_RULES = {
    "services/": ["controllers", "routers", "presentation"], # Domain layer must not import presentation
    "database/": ["controllers", "services", "business_logic"], # Data layer must not import domain/presentation
    "utils/": ["controllers", "services", "database"]        # Utilities must be stateless and leaf nodes
}

def check_file_conformance(filepath, rules=DEFAULT_RULES):
    violations = []
    
    # Identify which layer this file belongs to based on path
    norm_path = filepath.replace(os.sep, '/')
    file_layer = None
    for layer in rules.keys():
        if layer in norm_path:
            file_layer = layer
            break
            
    if not file_layer:
        return violations # No rules defined for this file's folder
        
    forbidden_list = rules[file_layer]
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        tree = ast.parse(content)
        
        for node in ast.walk(tree):
            # Check direct imports: import foo
            if isinstance(node, ast.Import):
                for alias in node.names:
                    for forbidden in forbidden_list:
                        if forbidden in alias.name:
                            violations.append({
                                "line": node.lineno,
                                "import": alias.name,
                                "reason": f"Layer {file_layer} is forbidden to import {forbidden}"
                            })
            # Check relative/from imports: from foo import bar
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    for forbidden in forbidden_list:
                        if forbidden in node.module:
                            violations.append({
                                "line": node.lineno,
                                "import": f"from {node.module} import ...",
                                "reason": f"Layer {file_layer} is forbidden to import {forbidden}"
                            })
    except Exception as e:
        # Silently skip files that cannot be parsed
        pass
        
    return violations

def run_conformance_checks(root_dir, rules=DEFAULT_RULES):
    report = {}
    total_violations = 0
    
    for dirpath, _, filenames in os.walk(root_dir):
        if any(part.startswith('.') for part in dirpath.split(os.sep)):
            continue
        for filename in filenames:
            if filename.endswith('.py'):
                filepath = os.path.join(dirpath, filename)
                violations = check_file_conformance(filepath, rules)
                if violations:
                    rel_path = os.path.relpath(filepath, root_dir).replace(os.sep, '/')
                    report[rel_path] = violations
                    total_violations += len(violations)
                    
    return {
        "status": "PASS" if total_violations == 0 else "FAIL",
        "total_violations": total_violations,
        "violations_by_file": report
    }

def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    if not os.path.exists(target_dir):
        print(f"Target directory {target_dir} does not exist.", file=sys.stderr)
        sys.exit(1)
        
    results = run_conformance_checks(target_dir)
    print(json.dumps(results, indent=2))
    sys.exit(0 if results["status"] == "PASS" else 1)

if __name__ == "__main__":
    main()
