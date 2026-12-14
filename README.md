## Code Review Assistant :

A Python-based **Static Code Analysis Tool** that evaluates source code quality across style, complexity, security, and documentation. Developed as part of a **Software Quality Assurance (SQA)** course project.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![Tests](https://img.shields.io/badge/Tests-pytest%205%20passed-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## Overview :

Manual code reviews are time-consuming and inconsistent. Code Review Assistant automates the first pass of a code review by combining industry-standard static analysis tools into a single, unified interface with a quality score and actionable improvement suggestions.

The tool operates **100% offline** — no source code ever leaves the user's machine.

---

## Features :

### Analysis Dimensions :
| Dimension | Tool Used | What It Detects |
|---|---|---|
| **Style (PEP8)** | `flake8` | Line length, spacing, unused imports, naming violations |
| **Complexity** | `radon` | High cyclomatic complexity, low maintainability index |
| **Security** | `bandit` | Hardcoded credentials, insecure `eval()`, risky patterns |
| **Documentation** | `ast` | Missing docstrings in functions and classes |

### Additional Capabilities :
- **Quality Score (0–100):** Weighted scoring — security issues carry the highest penalty.
- **Improvement Suggestions:** Human-readable recommendations for each issue category.
- **Input Options:** Paste code directly or upload a `.py` file.
- **Report Export:** Download detailed results as **JSON** or **CSV (Excel)**.
- **Fully Offline:** Analysis runs locally; no external API calls.

---

## Tech Stack :

- **Language:** Python 3.9+
- **UI Framework:** Streamlit
- **Analysis Libraries:** flake8, radon, bandit, ast
- **Testing:** pytest
- **Data Handling:** pandas

---

## Installation :

# 1. Clone the repository
git clone https://github.com/Mala01035/code-review-assistant.git
cd code-review-assistant

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

## Usage :
streamlit run app.py
Open http://localhost:8501 in your browser. Paste or upload Python code, click Analyze Code, and view the report.

## Testing :
The project includes 5 automated unit tests covering every analyzer and the score calculator.
pytest tests/test_analyzers.py -v

Test	                     Verifies

test_style_checker	      Detects unused imports / PEP8 violations
test_complexity_analyzer	Flags high cyclomatic complexity
test_security_analyzer	   Detects insecure eval() usage
test_docstring_analyzer	   Detects missing docstrings
test_score_calculator	   Applies correct scoring weights

## Project Structure :

code-review-assistant/
├── app.py                      # Main Streamlit application
├── analyzer/
│   ├── __init__.py
│   ├── style_checker.py        # PEP8 / flake8 analysis
│   ├── complexity.py           # radon complexity metrics
│   ├── security.py             # bandit security scan
│   ├── docstring_check.py      # ast-based docstring check
│   └── scorer.py               # Quality score + suggestions
├── sample_code/
│   └── bad_code.py             # Sample buggy code for testing
├── tests/
│   └── test_analyzers.py       # Automated pytest suite
├── requirements.txt
└── README.md

## Quality Score Model :

Issue                  Category	Points Deducted (per issue)

Security               	−15
Complexity	            −5
Documentation          	−2
Style	                  −1

Score is clamped to a minimum of 0.



## Author :
Malaika Shahzad
BS Software Engineering — 6th Semester
Software Quality Assurance Project

## License :
This project is developed for academic purposes and is available under the MIT License.

