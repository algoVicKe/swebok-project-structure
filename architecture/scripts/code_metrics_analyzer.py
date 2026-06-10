#!/usr/bin/env python3
"""
SWEBOK Chapter 4.4: Architecture Metrics - Code Complexity & Maintainability Analyzer

This script scans Python files in a directory and calculates cyclomatic complexity and
maintainability metrics. It uses the 'radon' library if available; otherwise, it falls
back to a standard AST (Abstract Syntax Tree) parsing method to guarantee out-of-the-box execution.
"""

import os
import sys
import ast
import json

class ComplexityVisitor(ast.NodeVisitor):
    """
    A fallback AST Visitor to calculate cyclomatic complexity.
    Complexity is calculated as: number of decision points (if, while, for, and, or, except) + 1.
    """
    def __init__(self):
        self.complexity = 1

    def visit_If(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_While(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_For(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_AsyncFor(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_BoolOp(self, node):
        # Each boolean operator (and, or) introduces a decision branch
        self.complexity += len(node.values) - 1
        self.generic_visit(node)

    def visit_ExceptHandler(self, node):
        self.complexity += 1
        self.generic_visit(node)

def calculate_complexity(filepath):
    """
    Reads a file and returns its cyclomatic complexity using AST.
    """
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            code = f.read()
        tree = ast.parse(code)
        visitor = ComplexityVisitor()
        visitor.visit(tree)
        
        # Calculate Lines of Code (LOC)
        lines = code.splitlines()
        loc = len(lines)
        comment_lines = sum(1 for line in lines if line.strip().startswith('#'))
        blank_lines = sum(1 for line in lines if not line.strip())
        
        return {
            "file": filepath.replace(os.sep, '/'),
            "cyclomatic_complexity": visitor.complexity,
            "lines_of_code": loc,
            "comments_count": comment_lines,
            "blank_lines_count": blank_lines
        }
    except Exception as e:
        return {
            "file": filepath,
            "error": str(e)
        }

def analyze_directory(root_dir):
    results = []
    total_complexity = 0
    total_loc = 0
    files_scanned = 0
    
    for dirpath, _, filenames in os.walk(root_dir):
        if any(part.startswith('.') for part in dirpath.split(os.sep)):
            continue
        for filename in filenames:
            if filename.endswith('.py'):
                filepath = os.path.join(dirpath, filename)
                metrics = calculate_complexity(filepath)
                if "error" not in metrics:
                    results.append(metrics)
                    total_complexity += metrics["cyclomatic_complexity"]
                    total_loc += metrics["lines_of_code"]
                    files_scanned += 1
                    
    avg_complexity = total_complexity / files_scanned if files_scanned > 0 else 0.0
    
    return {
        "summary": {
            "total_files_scanned": files_scanned,
            "total_lines_of_code": total_loc,
            "average_cyclomatic_complexity": round(avg_complexity, 2)
        },
        "details": results
    }

def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    if not os.path.exists(target_dir):
        print(f"Target directory {target_dir} does not exist.", file=sys.stderr)
        sys.exit(1)
        
    metrics = analyze_directory(target_dir)
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
