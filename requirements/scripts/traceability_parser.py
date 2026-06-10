#!/usr/bin/env python3
"""
SWEBOK Chapter 7.3: Requirements Tracing - Codebase Traceability Parser

This script scans codebase files recursively looking for requirement tags (e.g. REQ-AUTH-001)
in comments and generates a report mapping requirements to implementation files.
"""

import os
import re
import sys
import json

# Regex to match requirement tags in code comments
REQ_TAG_PATTERN = re.compile(r'\bREQ-[A-Z]+-[0-9]+\b', re.IGNORECASE)

# Target file extensions to scan
DEFAULT_EXTENSIONS = {'.py', '.js', '.ts', '.java', '.cpp', '.h', '.cs', '.go', '.yml', '.yaml', '.feature'}

def scan_codebase(root_dir, extensions=DEFAULT_EXTENSIONS):
    """
    Scans files in root_dir recursively and extracts requirement references.
    """
    trace_map = {}
    
    for dirpath, _, filenames in os.walk(root_dir):
        # Skip hidden directories like .git
        if any(part.startswith('.') for part in dirpath.split(os.sep)):
            continue
            
        for filename in filenames:
            ext = os.path.splitext(filename)[1].lower()
            if ext not in extensions:
                continue
                
            filepath = os.path.join(dirpath, filename)
            rel_path = os.path.relpath(filepath, root_dir)
            
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    for line_num, line in enumerate(f, 1):
                        matches = REQ_TAG_PATTERN.findall(line)
                        for match in matches:
                            tag = match.upper()
                            if tag not in trace_map:
                                trace_map[tag] = []
                            trace_map[tag].append({
                                "file": rel_path.replace(os.sep, '/'),
                                "line": line_num
                            })
            except Exception as e:
                # Silently skip files that cannot be read
                continue
                
    return trace_map

def main():
    # If a path is provided, scan it, otherwise scan parent folder
    target_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    if not os.path.exists(target_dir):
        print(f"Target directory {target_dir} does not exist.", file=sys.stderr)
        sys.exit(1)
        
    trace_report = scan_codebase(target_dir)
    print(json.dumps(trace_report, indent=2))

if __name__ == "__main__":
    main()
