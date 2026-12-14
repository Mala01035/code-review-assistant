"""
Complexity Analyzer Module
Calculates cyclomatic complexity and maintainability index using radon.
"""

from radon.complexity import cc_visit
from radon.metrics import mi_visit


def check_complexity(code_string):
    """
    Analyzes code complexity and maintainability.

    Args:
        code_string (str): Python source code as a string

    Returns:
        list: List of complexity-related issues
    """
    issues = []

    try:
        # 1. Cyclomatic complexity per function
        results = cc_visit(code_string)
        for block in results:
            if block.complexity > 5:
                issues.append({
                    "type": "High Complexity",
                    "name": block.name,
                    "line": block.lineno,
                    "complexity": block.complexity,
                    "message": (
                        f"Function '{block.name}' has a cyclomatic complexity of "
                        f"{block.complexity} (should be 5 or lower). "
                        f"Consider splitting it into smaller functions."
                    )
                })

        # 2. Maintainability index (overall)
        mi_score = mi_visit(code_string, multi=True)
        if mi_score < 65:
            issues.append({
                "type": "Low Maintainability",
                "score": round(mi_score, 2),
                "message": (
                    f"Maintainability Index is {round(mi_score, 2)} (should be 65 or higher). "
                    f"Consider simplifying the code."
                )
            })

        return issues

    except Exception as e:
        return [{"error": f"Complexity analysis error: {str(e)}"}]


# Quick test when run directly
if __name__ == "__main__":
    with open("sample_code/bad_code.py", "r") as f:
        code = f.read()

    print("\nChecking Complexity...\n")
    issues = check_complexity(code)

    if not issues:
        print("Complexity is acceptable.")
    else:
        for issue in issues:
            if "error" in issue:
                print(f"[ERROR] {issue['error']}")
            else:
                print(f"Line {issue.get('line', 'N/A')} | {issue['message']}")