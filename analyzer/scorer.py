"""
Score Calculator Module
Combines results from all analyzers into a single Quality Score (0-100)
and generates actionable improvement suggestions.
"""


def calculate_score(style_issues, complexity_issues, security_issues, doc_issues):
    """
    Calculates a quality score based on the number of issues found.
    Security issues carry the highest weight.

    Args:
        style_issues (list): Issues from style checker
        complexity_issues (list): Issues from complexity analyzer
        security_issues (list): Issues from security analyzer
        doc_issues (list): Issues from docstring checker

    Returns:
        int: Quality score between 0 and 100
    """
    score = 100

    score -= len(style_issues) * 1        # 1 point per style issue
    score -= len(complexity_issues) * 5   # 5 points per complexity issue
    score -= len(security_issues) * 15    # 15 points per security issue
    score -= len(doc_issues) * 2          # 2 points per missing docstring

    return max(0, score)


def generate_fix_suggestions(style_issues, complexity_issues, security_issues, doc_issues):
    """
    Generates human-readable improvement suggestions based on detected issues.

    Args:
        style_issues (list): Issues from style checker
        complexity_issues (list): Issues from complexity analyzer
        security_issues (list): Issues from security analyzer
        doc_issues (list): Issues from docstring checker

    Returns:
        list: List of suggestion strings
    """
    suggestions = []

    if len(security_issues) > 0:
        suggestions.append(
            "SECURITY: Remove hardcoded credentials and avoid insecure functions such as eval()."
        )
    if len(complexity_issues) > 0:
        suggestions.append(
            "COMPLEXITY: Split long, complex functions into smaller, focused functions."
        )
    if len(doc_issues) > 0:
        suggestions.append(
            "DOCUMENTATION: Add docstrings to every class and function using triple quotes."
        )
    if len(style_issues) > 0:
        suggestions.append(
            "STYLE: Fix formatting issues such as line length, spacing, and unused imports."
        )

    return suggestions


# Quick test when run directly
if __name__ == "__main__":
    print("\nScore Calculator Test\n")

    dummy_style = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    dummy_complexity = [1]
    dummy_security = [1, 2]
    dummy_docs = [1, 2, 3, 4, 5, 6, 7, 8]

    final_score = calculate_score(dummy_style, dummy_complexity, dummy_security, dummy_docs)
    print(f"Final Quality Score: {final_score}/100")

    print("\nSuggestions:")
    for fix in generate_fix_suggestions(dummy_style, dummy_complexity, dummy_security, dummy_docs):
        print(f"- {fix}")