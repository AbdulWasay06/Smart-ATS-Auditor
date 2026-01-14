import streamlit as st
import utils  # Importing our logic file

# 1. PAGE CONFIGURATION
st.set_page_config(
    page_title="Smart ATS Auditor",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. LOAD CUSTOM CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Load the style.css file we created
local_css("assets/style.css")

# 3. HEADER SECTION
st.markdown("<h1 style='text-align: center;'>🎯Smart ATS Auditor</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Optimize your resume for the ATS algorithm in seconds.{Powered by Llama-3 & Advanced Prompt Engineering.}</p>", unsafe_allow_html=True)
st.markdown("---")

# 4. INPUT SECTION
col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown("### 📌 Target Job Description")
    job_desc = st.text_area("Paste JD", height=300, placeholder="Paste the full job description here...", label_visibility="collapsed")

with col2:
    st.markdown("### 📄 Your Current Resume")
    resume_text = st.text_area("Paste Resume", height=300, placeholder="Paste your resume text here...", label_visibility="collapsed")

# 5. ACTION BUTTON
st.markdown("<br>", unsafe_allow_html=True)
analyze_btn = st.button("🚀 Run AI Analysis")

# 6. RESULTS SECTION
if analyze_btn:
    if job_desc and resume_text:
        with st.spinner("🤖 AI is reading your resume... Analyzing keywords... Computing match..."):
            
            # Call the function from utils.py
            data = utils.analyze_resume(resume_text, job_desc)
            
            if "error" in data:
                st.error(f"Error: {data['error']}")
            else:
                score = data.get("match_score", 0)
                keywords = data.get("missing_keywords", [])
                summary = data.get("summary_rewrite", "No summary generated.")
                tip = data.get("quick_tip", "Review your formatting.")
                
                # Determine Color based on score
                if score >= 80:
                    stroke_color = "#4ade80" # Green
                elif score >= 50:
                    stroke_color = "#facc15" # Yellow
                else:
                    stroke_color = "#f87171" # Red

                st.markdown("---")
                
                # --- DASHBOARD GRID ---
                r_col1, r_col2 = st.columns([1, 2], gap="large")
                
                # LEFT COLUMN: SCORE
                with r_col1:
                    st.markdown(f"""
                    <div class="css-card">
                        <h3 style="text-align: center;">Match Score</h3>
                        <div class="score-container">
                            <svg viewBox="0 0 36 36" class="circular-chart">
                                <path class="circle-bg" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
                                <path class="circle" stroke="{stroke_color}" stroke-dasharray="{score}, 100" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
                                <text x="18" y="20.35" class="percentage">{score}%</text>
                            </svg>
                        </div>
                        <p style="text-align: center; font-size: 0.9em; color: #8b949e !important;">{tip}</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                # RIGHT COLUMN: CONTENT
                with r_col2:
                    # Missing Keywords Box
                    st.markdown("""<div class="css-card"><h3>⚠️ Missing Keywords</h3>""", unsafe_allow_html=True)
                    keyword_html = ""
                    for k in keywords:
                        keyword_html += f'<span class="keyword-tag">{k}</span>'
                    st.markdown(keyword_html, unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Rewritten Summary Box
                    st.markdown(f"""
                    <div class="css-card">
                        <h3>📝 AI Suggested Summary</h3>
                        <p style="color: #c9d1d9 !important; line-height: 1.6;">{summary}</p>
                    </div>
                    """, unsafe_allow_html=True)

    else:
        st.warning("⚠️ Please fill in both the Job Description and Resume fields to proceed.")