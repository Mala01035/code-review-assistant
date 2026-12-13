"""
Score Calculator Module
Saare analyzers ke results ko combine karke 0-100 ka Quality Score banata hai.
"""

def calculate_score(style_issues, complexity_issues, security_issues, doc_issues):
    """
    Issues ki tadad ke hisaab se score calculate karta hai.
    Security issues ka weight zyada hota hai.
    """
    score = 100
    
    # Style issues (har issue par 1 point cut)
    score -= len(style_issues) * 1
    
    # Complexity issues (har issue par 5 point cut)
    score -= len(complexity_issues) * 5
    
    # Security issues (har issue par 15 point cut - sabse zyada weight)
    score -= len(security_issues) * 15
    
    # Documentation issues (har issue par 2 point cut)
    score -= len(doc_issues) * 2
    
    # Score 0 se kam nahi hona chahiye
    if score < 0:
        score = 0
        
    return score


def generate_fix_suggestions(style_issues, complexity_issues, security_issues, doc_issues):
    """
    Issues ke mutabiq user ko fix karne ke mashware deta hai.
    """
    suggestions = []
    
    if len(security_issues) > 0:
        suggestions.append("🚨 SECURITY: Hardcoded passwords aur eval() jaise functions hataayein.")
    if len(complexity_issues) > 0:
        suggestions.append("🔀 COMPLEXITY: Lambe functions ko chhote functions mein todein.")
    if len(doc_issues) > 0:
        suggestions.append("📝 DOCSTRINGS: Har function aur class ke upar triple quotes mein docstring likhein.")
    if len(style_issues) > 0:
        suggestions.append("🎨 STYLE: Code formatting theek karein (spaces, line length, unused imports).")
        
    return suggestions


# Quick test
if __name__ == "__main__":
    print("\n📊 Score Calculator Test\n")
    
    # Maan lein ke yeh humare analyzers ka output hai
    dummy_style = [1, 2, 3, 4, 5, 6, 7, 8, 9] # 9 issues
    dummy_complexity = [1] # 1 issue
    dummy_security = [1, 2] # 2 issues
    dummy_docs = [1, 2, 3, 4, 5, 6, 7, 8] # 8 issues
    
    final_score = calculate_score(dummy_style, dummy_complexity, dummy_security, dummy_docs)
    print(f"Final Quality Score: {final_score}/100")
    
    print("\nSuggestions:")
    fixes = generate_fix_suggestions(dummy_style, dummy_complexity, dummy_security, dummy_docs)
    for fix in fixes:
        print(f"- {fix}")