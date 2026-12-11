"""
Style Checker Module
pycodestyle ka use karke PEP8 style violations detect karta hai.
"""

import subprocess

def check_style(file_path):
    """
    Kisi Python file mein PEP8 style violations dhoondta hai.
    """
    try:
        # pycodestyle use kar rahe hain kyunki yeh simple text output deta hai
        result = subprocess.run(
            ["pycodestyle", file_path],
            capture_output=True,
            text=True,
            timeout=30
        )

        issues = []
        # Output ko line by line padho
        for line in result.stdout.strip().split("\n"):
            if not line.strip():
                continue
            
            # Output format hota hai: file_path:line:col: code message
            parts = line.split(":", 3)
            if len(parts) == 4:
                issues.append({
                    "line": parts[1].strip(),
                    "column": parts[2].strip(),
                    "code": parts[3].strip().split(" ")[0], # E501, F401 etc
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