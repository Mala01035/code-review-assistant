"""
Security Analyzer Module
Detects security vulnerabilities using bandit.
"""

import subprocess
import json


def check_security(file_path):
    """
    Detects security vulnerabilities in a Python file using bandit.

    Args:
        file_path (str): Path to the Python file

    Returns:
        list: List of security issues
    """
    try:
        result = subprocess.run(
            ["bandit", "-f", "json", file_path],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.stdout.strip():
            data = json.loads(result.stdout)
            issues = []

            for issue in data.get("results", []):
                issues.append({
                    "line": issue.get("line_number"),
                    "issue_text": issue.get("issue_text"),
                    "severity": issue.get("issue_severity", "MEDIUM"),
                    "confidence": issue.get("issue_confidence", "HIGH")
                })
            return issues
        else:
            return []

    except subprocess.TimeoutExpired:
        return [{"error": "Security analysis timed out."}]
    except json.JSONDecodeError:
        return [{"error": "Failed to parse bandit output."}]
    except Exception as e:
        return [{"error": f"Unexpected error: {str(e)}"}]


# Quick test when run directly
if __name__ == "__main__":
    test_file = "sample_code/bad_code.py"
    print(f"\nChecking Security for: {test_file}\n")

    issues = check_security(test_file)

    print(f"Total security issues found: {len(issues)}\n")
    for issue in issues:
        if "error" in issue:
            print(f"[ERROR] {issue['error']}")
        else:
            print(f"Line {issue['line']:>3} | {issue['severity']:>6} | {issue['issue_text']}")