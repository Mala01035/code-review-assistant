"""
Style Checker Module
Detects PEP8 style violations and unused imports using flake8.
"""

import subprocess


def check_style(file_path):
    """
    Detects PEP8 style violations in a Python file.

    Args:
        file_path (str): Path to the Python file

    Returns:
        list: List of issues, each as a dict {line, column, code, message, severity}
    """
    try:
        result = subprocess.run(
            ["flake8", file_path],
            capture_output=True,
            text=True,
            timeout=30
        )

        issues = []
        for line in result.stdout.strip().split("\n"):
            if not line.strip():
                continue

            parts = line.split(":", 3)
            if len(parts) == 4:
                issues.append({
                    "line": parts[1].strip(),
                    "column": parts[2].strip(),
                    "code": parts[3].strip().split(" ")[0],
                    "message": parts[3].strip(),
                    "severity": "MEDIUM"
                })

        return issues

    except subprocess.TimeoutExpired:
        return [{"error": "Style analysis timed out."}]
    except Exception as e:
        return [{"error": f"Unexpected error: {str(e)}"}]


# Quick test when run directly
if __name__ == "__main__":
    test_file = "sample_code/bad_code.py"
    print(f"\nAnalyzing: {test_file}\n")

    issues = check_style(test_file)

    print(f"Total issues found: {len(issues)}\n")
    for issue in issues:
        if "error" in issue:
            print(f"[ERROR] {issue['error']}")
        else:
            print(f"Line {issue['line']:>3} | {issue['code']:>5} | {issue['message']}")