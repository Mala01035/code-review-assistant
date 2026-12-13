import streamlit as st
import tempfile
import os

# Apne banaye hue analyzers import karein
from analyzer.style_checker import check_style
from analyzer.complexity import check_complexity
from analyzer.security import check_security
from analyzer.docstring_check import check_docstrings
from analyzer.scorer import calculate_score, generate_fix_suggestions

# Page ki setting
st.set_page_config(page_title="Code Review Assistant", page_icon="🔍", layout="wide")

st.title("🔍 Code Review Assistant")
st.markdown("Apna Python code paste karein aur uski quality check karein!")

# Code input lene ke liye text area
code_input = st.text_area("Yahan apna code paste karein:", height=300)

# Button dabane par yeh chalega
if st.button("Analyze Code", type="primary"):
    if not code_input.strip():
        st.warning("⚠️ Pehle koi code toh paste karein!")
    else:
        with st.spinner("Analyzing code..."):
            # 1. Temp file banana (flake8 aur bandit ko file chahiye hoti hai)
            with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
                f.write(code_input)
                temp_path = f.name

            # 2. Saare analyzers run karein
            style_issues = check_style(temp_path)
            complexity_issues = check_complexity(code_input)
            security_issues = check_security(temp_path)
            doc_issues = check_docstrings(code_input)

            # 3. Temp file delete karein
            os.unlink(temp_path)

            # 4. Score calculate karein
            score = calculate_score(style_issues, complexity_issues, security_issues, doc_issues)
            suggestions = generate_fix_suggestions(style_issues, complexity_issues, security_issues, doc_issues)

        # ================= RESULTS DISPLAY =================
        
        st.success("✅ Analysis Complete!")
        
        # Score aur Summary
        col1, col2 = st.columns(2)
        with col1:
            # Score ke hisaab se color
            if score >= 80:
                st.metric(label="Quality Score", value=f"{score}/100", delta="Good")
            elif score >= 50:
                st.metric(label="Quality Score", value=f"{score}/100", delta="Needs Improvement", delta_color="off")
            else:
                st.metric(label="Quality Score", value=f"{score}/100", delta="Poor", delta_color="inverse")
                
        with col2:
            total_issues = len(style_issues) + len(complexity_issues) + len(security_issues) + len(doc_issues)
            st.metric(label="Total Issues Found", value=total_issues)

        st.divider()

        # Suggestions section
        if suggestions:
            st.subheader("💡 How to Improve:")
            for sug in suggestions:
                st.info(sug)

        # Tabs mein details
        st.subheader("📋 Detailed Report")
        tab1, tab2, tab3, tab4 = st.tabs(["Style (PEP8)", "Complexity", "Security", "Docstrings"])

        with tab1:
            if style_issues and "error" not in style_issues[0]:
                st.dataframe(style_issues, use_container_width=True)
            else:
                st.success("Style bilkul theek hai! ✅")

        with tab2:
            if complexity_issues and "error" not in complexity_issues[0]:
                st.dataframe(complexity_issues, use_container_width=True)
            else:
                st.success("Complexity bilkul theek hai! ✅")

        with tab3:
            if security_issues and "error" not in security_issues[0]:
                st.dataframe(security_issues, use_container_width=True)
            else:
                st.success("Koi security issue nahi mila! ✅")

        with tab4:
            if doc_issues and "error" not in doc_issues[0]:
                st.dataframe(doc_issues, use_container_width=True)
            else:
                st.success("Saari docstrings mojood hain! ✅")
