#  Code Review Assistant

Ek Python-based **Static Code Analysis Tool** jo code ki quality check karta hai. Yeh tool **Software Quality Assurance (SQA)** project ke tehat banaya gaya hai.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red.svg)
![Testing](https://img.shields.io/badge/Testing-pytest-green.svg)

##  Features

Yeh tool Python code ko 4 dimensions par analyze karta hai:
1. **Style Analysis (PEP8):** flake8 ka use karke line length, unused imports, aur spacing check karta hai.
2. **Complexity Analysis:** radon ka use karke cyclomatic complexity aur maintainability check karta hai.
3. **Security Analysis:** bandit ka use karke hardcoded passwords aur insecure functions (`eval`) pakadta hai.
4. **Documentation Check:** ast module ka use karke missing docstrings check karta hai.

**Additional Features:**
- 0-100 **Quality Score** calculate karta hai.
- Issues ko fix karne ke liye **Suggestions** deta hai.
- Result ko **JSON** aur **CSV (Excel)** format mein download karne ki sahulat deta hai.
- 100% **Offline** kaam karta hai (privacy safe).

##  Technologies Used
- **Language:** Python 3.9+
- **UI Framework:** Streamlit
- **Analysis Libraries:** flake8, radon, bandit, ast
- **Testing:** pytest
- **Data Handling:** pandas

##  Installation & Setup

1. **Repository Clone Karein:**
   ```bash
   git clone https://github.com/Mala01035/code-review-assistant.git
   cd code-review-assistant

Virtual Environment Banayein:

python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

Dependencies Install Karein:

pip install -r requirements.txt

How to Run:

streamlit run app.py
Browser mein http://localhost:8501 khul jayega. Wahan apna code paste ya file upload karke analyze karein!

How to Run Tests:

pytest tests/test_analyzers.py -v

Project Structure:

code-review-assistant/
├── app.py                  # Main Streamlit Application
├── analyzer/               # Core analysis modules
│   ├── style_checker.py
│   ├── complexity.py
│   ├── security.py
│   ├── docstring_check.py
│   └── scorer.py
├── sample_code/
│   └── bad_code.py         # Buggy code for testing
├── tests/
│   └── test_analyzers.py   # Pytest test cases
└── requirements.txt



Developed by: Malaika Shahzad
(BS Software Engineering - 6th Semester)
