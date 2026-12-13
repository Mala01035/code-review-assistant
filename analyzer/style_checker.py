"""
Style Checker Module
flake8 ka use karke PEP8 style aur unused imports detect karta hai.
"""

import subprocess

def check_style(file_path):
    """
    Kisi Python file mein PEP8 style violations aur unused imports dhoondta hai.
    """
    try:
        # flake8 ko bina JSON ke chalayein, taake simple text output aaye
        result = subprocess.run(
            ["flake8", file_path],
            capture_output=True,
            text=True,
            timeout=30
        )

        issues = []
        # Flake8 ka output format hota hai: file_path:line:col: CODE message
        for line in result.stdout.strip().split("\n"):
            if not line.strip():
                continue
            
            parts = line.split(":", 3)
            if len(parts) == 4:
                issues.append({
                    "line": parts[1].strip(),
                    "column": parts[2].strip(),
                    "code": parts[3].strip().split(" ")[0], # Yeh F401, E501 waghera nikalega
                    "message": parts[3].strip(),
                    "severity": "MEDIUM"
                })

        return issues

    except subprocess.TimeoutExpired:
        return [{"error": "Analysis timeout ho gaya"}]
    except Exception as e:
        return [{"error": f"Unexpected error: {str(e)}"}]


# Quick test - is file ko directly run karne pe
if __name__ == "__main__":
    test_file = "sample_code/bad_code.py"
    print(f"\n🔍 Analyzing: {test_file}\n")

    issues = check_style(test_file)

    print(f"Total issues found: {len(issues)}\n")
    for issue in issues:
        if "error" in issue:
            print(f"❌ {issue['error']}")
        else:
            print(f"Line {issue['line']:>3} | {issue['code']:>5} | {issue['message']}")