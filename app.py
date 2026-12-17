import streamlit as st
import tempfile
import os
import json
import pandas as pd

from analyzer.style_checker import check_style
from analyzer.complexity import check_complexity
from analyzer.security import check_security
from analyzer.docstring_check import check_docstrings
from analyzer.scorer import calculate_score, generate_fix_suggestions

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Code Review Assistant",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= CUSTOM CSS =================
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf3 100%);
    }

    /* Header banner */
    .hero-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    .hero-header h1 {
        color: white !important;
        font-size: 2.6rem;
        margin-bottom: 0.5rem;
        font-weight: 800;
    }
    .hero-header p {
        color: rgba(255,255,255,0.92);
        font-size: 1.1rem;
        margin: 0;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: white;
        border-radius: 14px;
        padding: 1.5rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        border-left: 5px solid #667eea;
    }
    div[data-testid="stMetricLabel"] {
        font-weight: 600;
        color: #555;
    }
    div[data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 800;
        color: #333;
    }

    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: white;
        padding: 8px;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        color: #666;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.7rem 2rem;
        font-weight: 700;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }

    /* Download buttons */
    .stDownloadButton > button {
        background: white;
        color: #667eea;
        border: 2px solid #667eea;
        border-radius: 10px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stDownloadButton > button:hover {
        background: #667eea;
        color: white;
    }

    /* Grade badge */
    .grade-badge {
        display: inline-block;
        padding: 0.6rem 1.5rem;
        border-radius: 50px;
        font-weight: 800;
        font-size: 1.3rem;
        margin-top: 0.5rem;
    }
    .grade-a { background: #d4edda; color: #155724; }
    .grade-b { background: #cce5ff; color: #004085; }
    .grade-c { background: #fff3cd; color: #856404; }
    .grade-d { background: #ffe5d0; color: #8a4b08; }
    .grade-f { background: #f8d7da; color: #721c24; }

    /* Dataframe */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }

    /* Success/Info/Warning boxes */
    .stAlert {
        border-radius: 10px;
    }

    /* Section headings */
    h3 {
        color: #333;
        font-weight: 700;
    }
</style>
""", unsafe_allow_html=True)

# ================= HERO HEADER =================
st.markdown("""
<div class="hero-header">
    <h1>🔍 Code Review Assistant</h1>
    <p>Automated Python Code Quality Analysis — Style • Complexity • Security • Documentation</p>
</div>
""", unsafe_allow_html=True)

# ================= INPUT SECTION =================
tab_paste, tab_upload = st.tabs(["📝 Paste Code", "📁 Upload File"])

code_input = ""

with tab_paste:
    pasted_code = st.text_area(
        "Paste your Python code here:",
        height=300,
        placeholder="# Paste your Python code here..."
    )
    if pasted_code:
        code_input = pasted_code

with tab_upload:
    uploaded_file = st.file_uploader("Upload a .py file", type=["py"])
    if uploaded_file is not None:
        code_input = uploaded_file.getvalue().decode("utf-8")
        st.success(f"File '{uploaded_file.name}' loaded successfully.")

st.write("")

# ================= ANALYZE BUTTON =================
col_btn_1, col_btn_2, col_btn_3 = st.columns([1, 1, 1])
with col_btn_2:
    analyze_clicked = st.button("🚀 Analyze Code", type="primary", use_container_width=True)

if analyze_clicked:
    if not code_input.strip():
        st.warning("⚠️ Please paste or upload some code first.")
    else:
        with st.spinner("Analyzing code..."):
            with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
                f.write(code_input)
                temp_path = f.name

            style_issues = check_style(temp_path)
            complexity_issues = check_complexity(code_input)
            security_issues = check_security(temp_path)
            doc_issues = check_docstrings(code_input)

            os.unlink(temp_path)

            score = calculate_score(
                style_issues, complexity_issues, security_issues, doc_issues
            )
            suggestions = generate_fix_suggestions(
                style_issues, complexity_issues, security_issues, doc_issues
            )

        # ================= RESULTS =================
        st.markdown("---")
        st.markdown("### 📊 Analysis Results")

        total_issues = (
            len(style_issues)
            + len(complexity_issues)
            + len(security_issues)
            + len(doc_issues)
        )

        # Grade calculate karein
        if score >= 90:
            grade, grade_class = "A+", "grade-a"
        elif score >= 80:
            grade, grade_class = "A", "grade-a"
        elif score >= 70:
            grade, grade_class = "B", "grade-b"
        elif score >= 60:
            grade, grade_class = "C", "grade-c"
        elif score >= 50:
            grade, grade_class = "D", "grade-d"
        else:
            grade, grade_class = "F", "grade-f"

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(label="🏆 Quality Score", value=f"{score}/100")
            st.markdown(
                f'<div class="grade-badge {grade_class}">Grade: {grade}</div>',
                unsafe_allow_html=True
            )

        with col2:
            st.metric(label="📋 Total Issues", value=total_issues)

        with col3:
            if total_issues == 0:
                status = "Excellent ✅"
            elif total_issues <= 5:
                status = "Good 👍"
            elif total_issues <= 15:
                status = "Needs Work ⚠️"
            else:
                status = "Critical 🚨"
            st.metric(label="🎯 Overall Status", value=status)

        # Progress bar
        st.progress(score / 100)

        st.divider()

        # Suggestions
        if suggestions:
            st.markdown("### 💡 How to Improve")
            for suggestion in suggestions:
                st.info(suggestion)

        # Detailed report
        st.markdown("### 📋 Detailed Report")
        tab1, tab2, tab3, tab4 = st.tabs(
            ["🎨 Style (PEP8)", "🔀 Complexity", "🔒 Security", "📝 Docstrings"]
        )

        with tab1:
            if style_issues and "error" not in style_issues[0]:
                st.dataframe(style_issues, use_container_width=True)
            else:
                st.success("No style issues detected.")

        with tab2:
            if complexity_issues and "error" not in complexity_issues[0]:
                st.dataframe(complexity_issues, use_container_width=True)
            else:
                st.success("No complexity issues detected.")

        with tab3:
            if security_issues and "error" not in security_issues[0]:
                st.dataframe(security_issues, use_container_width=True)
            else:
                st.success("No security issues detected.")

        with tab4:
            if doc_issues and "error" not in doc_issues[0]:
                st.dataframe(doc_issues, use_container_width=True)
            else:
                st.success("All docstrings are present.")

        # ================= DOWNLOAD REPORT =================
        st.divider()
        st.markdown("### 📥 Download Report")

        report_data = {
            "Quality_Score": score,
            "Grade": grade,
            "Total_Issues": total_issues,
            "Suggestions": suggestions,
            "Style_Issues": style_issues,
            "Complexity_Issues": complexity_issues,
            "Security_Issues": security_issues,
            "Docstring_Issues": doc_issues
        }

        json_string = json.dumps(report_data, indent=4)

        col_dl1, col_dl2 = st.columns(2)
        with col_dl1:
            st.download_button(
                label="📄 Download as JSON",
                data=json_string,
                file_name="code_review_report.json",
                mime="application/json",
                use_container_width=True
            )

        csv_data = []
        for issue in style_issues:
            if "error" not in issue:
                csv_data.append({
                    "Type": "Style",
                    "Line": issue.get("line"),
                    "Message": issue.get("message"),
                    "Severity": issue.get("severity")
                })
        for issue in complexity_issues:
            if "error" not in issue:
                csv_data.append({
                    "Type": "Complexity",
                    "Line": issue.get("line", "N/A"),
                    "Message": issue.get("message"),
                    "Severity": "High"
                })
        for issue in security_issues:
            if "error" not in issue:
                csv_data.append({
                    "Type": "Security",
                    "Line": issue.get("line"),
                    "Message": issue.get("issue_text"),
                    "Severity": issue.get("severity")
                })
        for issue in doc_issues:
            if "error" not in issue:
                csv_data.append({
                    "Type": "Docstring",
                    "Line": issue.get("line"),
                    "Message": issue.get("message"),
                    "Severity": "Medium"
                })

        with col_dl2:
            if csv_data:
                df = pd.DataFrame(csv_data)
                csv_string = df.to_csv(index=False)
                st.download_button(
                    label="📊 Download as CSV (Excel)",
                    data=csv_string,
                    file_name="code_review_report.csv",
                    mime="text/csv",
                    use_container_width=True
                )
        