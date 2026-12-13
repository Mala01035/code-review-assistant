"""
Docstring Checker Module
Python ke 'ast' module ka use karke check karta hai ke functions aur classes mein docstrings hain ya nahi.
"""

import ast

def check_docstrings(code_string):
    """
    Functions aur Classes mein missing docstrings dhoondta hai.
    """
    issues = []
    
    try:
        # Code ko AST (Abstract Syntax Tree) mein convert karein
        tree = ast.parse(code_string)
        
        for node in ast.walk(tree):
            # Check karein ke node Function hai ya Class
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                # Agar docstring mojood nahi hai
                if not ast.get_docstring(node):
                    node_type = "Class" if isinstance(node, ast.ClassDef) else "Function"
                    issues.append({
                        "line": node.lineno,
                        "type": node_type,
                        "name": node.name,
                        "message": f"{node_type} '{node.name}' mein docstring missing hai."
                    })
        return issues

    except SyntaxError:
        return [{"error": "Code mein syntax error hai, docstrings check nahi ho sakti."}]
    except Exception as e:
        return [{"error": f"Unexpected error: {str(e)}"}]


# Quick test
if __name__ == "__main__":
    with open("sample_code/bad_code.py", "r") as f:
        code = f.read()
        
    print("\n📝 Checking Docstrings...\n")
    issues = check_docstrings(code)
    
    if not issues:
        print("✅ Saari classes aur functions mein docstrings hain!")
    else:
        print(f"Total missing docstrings: {len(issues)}\n")
        for issue in issues:
            if "error" in issue:
                print(f"❌ {issue['error']}")
            else:
                print(f"Line {issue['line']:>3} | {issue['type']:>8} | {issue['message']}")