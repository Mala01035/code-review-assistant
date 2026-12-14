"""
Automated Test Cases for Code Review Assistant
Verifies that each analyzer correctly detects the issues it is designed to find.
"""

import sys
import os

# Allow tests to import modules from the project root
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer.style_checker import check_style
from analyzer.complexity import check_complexity
from analyzer.security import check_security
from analyzer.docstring_check import check_docstrings
from analyzer.scorer import calculate_score


# ==========================================
# TEST 1: Style Checker
# ==========================================
def test_style_checker(tmp_path):
    """Style checker should detect unused imports and PEP8 violations."""
    code = "import os\n\nprint('Hello')"
    file_path = tmp_path / "sample.py"
    file_path.write_text(code)

    issues = check_style(str(file_path))

    assert len(issues) > 0
    issue_text = str(issues)
    assert ("F401" in issue_text) or ("import" in issue_text.lower())


# ==========================================
# TEST 2: Complexity Analyzer
# ==========================================
def test_complexity_analyzer():
    """Complexity analyzer should flag functions with high cyclomatic complexity."""
    code = """
def complex_function(x):
    if x > 0:
        if x < 10:
            if x == 5:
                return True
            elif x == 6:
                return False
        elif x == 20:
            return True
    elif x < 0:
        return False
    return None
    """
    issues = check_complexity(code)

    assert len(issues) > 0
    assert "High Complexity" in issues[0]["type"]


# ==========================================
# TEST 3: Security Analyzer
# ==========================================
def test_security_analyzer(tmp_path):
    """Security analyzer should detect insecure function usage such as eval()."""
    code = "def run_code(x):\n    return eval(x)"
    file_path = tmp_path / "insecure.py"
    file_path.write_text(code)

    issues = check_security(str(file_path))

    assert len(issues) > 0
    assert any(
        "insecure function" in issue.get("issue_text", "").lower()
        for issue in issues
    )


# ==========================================
# TEST 4: Docstring Analyzer
# ==========================================
def test_docstring_analyzer():
    """Docstring checker should detect functions missing docstrings."""
    code = """
def function_without_docstring():
    return True
    """
    issues = check_docstrings(code)

    assert len(issues) > 0
    assert "missing a docstring" in issues[0]["message"].lower()


# ==========================================
# TEST 5: Score Calculator
# ==========================================
def test_score_calculator():
    """Score calculator should apply correct weights to each issue category."""
    style = [1, 2, 3]        # 3 issues  -> -3 points
    complexity = [1]         # 1 issue   -> -5 points
    security = [1]           # 1 issue   -> -15 points
    docs = [1, 2]            # 2 issues  -> -4 points

    # Expected score: 100 - (3 + 5 + 15 + 4) = 73
    score = calculate_score(style, complexity, security, docs)

    assert score == 73