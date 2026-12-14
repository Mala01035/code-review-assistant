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

# Page configuration
st.set_page_config(
    page_title="Code Review Assistant",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Code Review Assistant")
st.markdown(
    "Paste your Python code or upload a `.py` file to analyze its quality "
    "across style, complexity, security, and documentation."
)

# Input tabs
tab_paste, tab_upload = st.tabs(["📝 Paste Code", "📁 Upload File"])

code_input = ""

with tab_paste:
    pasted_code = st.text_area("Paste your code here:", height=300)
    if pasted_code:
        code_input = pasted_code

with tab_upload:
    uploaded_file = st.file_uploader("Upload a .py file", type=["py"])
    if uploaded_file is not None:
        code_input = uploaded_file.getvalue().decode("utf-8")
        st.success(f"File '{uploaded_file.name}' loaded successfully.")

st.divider()

# Analyze button
if st.button("Analyze Code", type="primary"):
    if not code_input.strip():
        st.warning("Please paste or upload some code first.")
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
        st.success("Analysis complete.")

        col1, col2 = st.columns(2)
        with col1:
            if score >= 80:
                st.metric(label="Quality Score", value=f"{score}/100", delta="Good")
            elif score >= 50:
                st.metric(
                    label="Quality Score",
                    value=f"{score}/100",
                    delta="Needs Improvement",
                    delta_color="off"
                )
            else:
                st.metric(
                    label="Quality Score",
                    value=f"{score}/100",
                    delta="Poor",
                    delta_color="inverse"
                )

        with col2:
            total_issues = (
                len(style_issues)
                + len(complexity_issues)
                + len(security_issues)
                + len(doc_issues)
            )
            st.metric(label="Total Issues Found", value=total_issues)

        st.divider()

        # Suggestions
        if suggestions:
            st.subheader("💡 How to Improve")
            for suggestion in suggestions:
                st.info(suggestion)

        # Detailed report tabs
        st.subheader("📋 Detailed Report")
        tab1, tab2, tab3, tab4 = st.tabs(
            ["Style (PEP8)", "Complexity", "Security", "Docstrings"]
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
        st.subheader("📥 Download Report")

        # JSON report
        report_data = {
            "Quality_Score": score,
            "Total_Issues": total_issues,
            "Suggestions": suggestions,
            "Style_Issues": style_issues,
            "Complexity_Issues": complexity_issues,
            "Security_Issues": security_issues,
            "Docstring_Issues": doc_issues
        }

        json_string = json.dumps(report_data, indent=4)

        st.download_button(
            label="Download Report as JSON",
            data=json_string,
            file_name="code_review_report.json",
            mime="application/json"
        )

        # CSV report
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

        if csv_data:
            df = pd.DataFrame(csv_data)
            csv_string = df.to_csv(index=False)

            st.download_button(
                label="Download Report as CSV (Excel)",
                data=csv_string,
                file_name="code_review_report.csv",
                mime="text/csv"
            )