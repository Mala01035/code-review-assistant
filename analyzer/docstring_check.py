"""
Docstring Checker Module
Detects missing docstrings in functions and classes using Python's ast module.
"""

import ast


def check_docstrings(code_string):
    """
    Detects missing docstrings in functions and classes.

    Args:
        code_string (str): Python source code as a string

    Returns:
        list: List of missing docstring issues
    """
    issues = []

    try:
        tree = ast.parse(code_string)

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                if not ast.get_docstring(node):
                    node_type = "Class" if isinstance(node, ast.ClassDef) else "Function"
                    issues.append({
                        "line": node.lineno,
                        "type": node_type,
                        "name": node.name,
                        "message": f"{node_type} '{node.name}' is missing a docstring."
                    })
        return issues

    except SyntaxError:
        return [{"error": "Syntax error in code. Docstrings could not be checked."}]
    except Exception as e:
        return [{"error": f"Unexpected error: {str(e)}"}]


# Quick test when run directly
if __name__ == "__main__":
    with open("sample_code/bad_code.py", "r") as f:
        code = f.read()

    print("\nChecking Docstrings...\n")
    issues = check_docstrings(code)

    if not issues:
        print("All classes and functions have docstrings.")
    else:
        print(f"Total missing docstrings: {len(issues)}\n")
        for issue in issues:
            if "error" in issue:
                print(f"[ERROR] {issue['error']}")
            else:
                print(f"Line {issue['line']:>3} | {issue['type']:>8} | {issue['message']}")