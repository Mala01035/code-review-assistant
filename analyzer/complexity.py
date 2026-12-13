"""
Complexity Analyzer Module
radon ka use karke code ki complexity aur maintainability check karta hai.
"""

from radon.complexity import cc_visit
from radon.metrics import mi_visit

def check_complexity(code_string):
    """
    Code ki cyclomatic complexity aur maintainability index check karta hai.
    """
    issues = []
    
    try:
        # 1. Cyclomatic Complexity check (har function ki)
        results = cc_visit(code_string)
        for block in results:
            # Hum limit 5 kar rahe hain taake test code pakda jaye
            severity = "HIGH" if block.complexity > 5 else "OK"
            
            if block.complexity > 5:
                issues.append({
                    "type": "High Complexity",
                    "name": block.name,
                    "line": block.lineno,
                    "complexity": block.complexity,
                    "message": f"Function '{block.name}' ki complexity {block.complexity} hai (5 se kam honi chahiye). Isko chhote functions mein todein."
                })

        # 2. Maintainability Index check (overall)
        mi_score = mi_visit(code_string, multi=True)
        
        # Agar score 65 se kam ho toh issue add karein
        if mi_score < 65:
            issues.append({
                "type": "Low Maintainability",
                "score": round(mi_score, 2),
                "message": f"Code ka Maintainability Index {round(mi_score, 2)} hai (65+ hona chahiye). Code ko simplify karein."
            })
            
        return issues

    except Exception as e:
        return [{"error": f"Complexity check mein error: {str(e)}"}]

# Quick test - is file ko directly run karne ke liye
if __name__ == "__main__":
    with open("sample_code/bad_code.py", "r") as f:
        code = f.read()
        
    print("\n🔍 Checking Complexity...\n")
    issues = check_complexity(code)
    
    if not issues:
        print("✅ Complexity theek hai!")
    else:
        for issue in issues:
            if "error" in issue:
                print(f"❌ {issue['error']}")
            else:
                print(f"⚠️ Line {issue.get('line', 'N/A')} | {issue['message']}")