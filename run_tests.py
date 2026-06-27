#!/usr/bin/env python
"""
Run the test automation suite
"""
import sys
import subprocess
import os
from pathlib import Path

def run_tests(markers=None, parallel=False):
    """Run test suite"""
    # Install playwright browsers
    subprocess.run(["playwright", "install"], check=True)
    
    # Build pytest command
    cmd = ["pytest"]
    
    # Add markers if specified
    if markers:
        cmd.extend(["-m", markers])
    
    # Add parallel execution
    if parallel:
        cmd.extend(["-n", "auto"])
    
    # Run tests
    result = subprocess.run(cmd, capture_output=False)
    
    # Generate report
    print("\n" + "="*50)
    print("Test Execution Complete!")
    print("="*50)
    print("Reports available at:")
    print("  - HTML Report: reports/html/report.html")
    print("  - Screenshots: reports/screenshots/")
    print("  - Logs: logs/automation.log")
    print("="*50)
    
    sys.exit(result.returncode)

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run Playwright Automation Tests")
    parser.add_argument("-m", "--markers", help="Pytest markers to run (e.g., smoke, regression)")
    parser.add_argument("-p", "--parallel", action="store_true", help="Run tests in parallel")
    
    args = parser.parse_args()
    
    run_tests(markers=args.markers, parallel=args.parallel)