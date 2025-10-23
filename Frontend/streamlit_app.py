# streamlit_app.py
import streamlit as st
from dataclasses import dataclass
from typing import List
from backend_service import generate_cv  # Backend API call
import markdown2

# -------------------------
# Data model
# -------------------------
@dataclass
class CVData:
    full_name: str
    job_title: str
    skills: List[str]
    experience: str
    education: str

# -------------------------
# Streamlit page config
# -------------------------
st.set_page_config(page_title="AI CV Generator", layout="wide")

# -------------------------
# Custom CSS for better design
# -------------------------
st.markdown("""
<style>
body {
    background-color: #f3f4f6;
}
.stTextInput > div > div > input,
.stTextArea textarea {
    border-radius: 10px;
    border: 1px solid #d1d5db;
    padding: 10px;
    background-color: #ffffff;
}
.stButton button {
    background: linear-gradient(90deg, #2563eb, #4f46e5);
    color: white;
    border: none;
    padding: 0.6em 2em;
    border-radius: 10px;
    font-size: 1em;
    font-weight: 600;
    transition: 0.3s;
}
.stButton button:hover {
    background: linear-gradient(90deg, #1d4ed8, #4338ca);
    transform: scale(1.02);
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# Page title
# -------------------------
st.title("🧠 AI-Powered CV Generator")
st.markdown("Craft a professional CV instantly using AI. Fill in your details and see the live preview!")

# -------------------------
# Form layout
# -------------------------
st.markdown("---")
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 🧾 Enter Your Details")
    full_name = st.text_input("Full Name", placeholder="e.g., Bensaid Hamza")
    job_title = st.text_input("Job Title", placeholder="e.g., Software Engineer")
    skills_input = st.text_area("Skills (one per line)", placeholder="Python\nAngular\nSQL")
    experience = st.text_area("Experience", placeholder="Describe your professional experience...")
    education = st.text_area("Education", placeholder="e.g., B.Sc. in Computer Science, ESPRIT, 2023")

    generate_btn = st.button("✨ Generate CV")

with col2:
    st.markdown("### 📄 Live Preview")
    if full_name or job_title or skills_input or experience or education:
        # Convert live preview text to markdown HTML
        preview_md = f"""
# {full_name}
## {job_title}

---

**🧠 Skills**  
{skills_input}

**💼 Experience**  
{experience}

**🎓 Education**  
{education}
"""
        preview_html = markdown2.markdown(preview_md)
        st.markdown(f"""
        <div style="
            background-color:#ffffff;
            padding:2rem;
            border-radius:15px;
            box-shadow:0 4px 20px rgba(0,0,0,0.08);
            font-family:'Segoe UI', sans-serif;
            line-height:1.6;
        ">
            <div style="border-left:6px solid #2563eb; padding-left:15px; margin-bottom:20px;">
                {preview_html}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info("👈 Start typing on the left to see your live preview here!")

# -------------------------
# Generate CV (Backend)
# -------------------------
if generate_btn:
    skills = [s.strip() for s in skills_input.split("\n") if s.strip()]
    cv_data = {
        "full_name": full_name,
        "job_title": job_title,
        "skills": skills,
        "experience": experience,
        "education": education,
    }

    with st.spinner("🪄 Generating your CV..."):
        try:
            generated = generate_cv(cv_data)
            st.session_state["generated_cv"] = generated
            st.session_state["cv_data"] = cv_data
            st.success("✅ CV generated successfully!")
        except Exception as e:
            st.error(f"Error generating CV: {e}")

# -------------------------
# Display AI-Generated CV
# -------------------------
if "generated_cv" in st.session_state:
    generated = st.session_state["generated_cv"]
    summary_text = generated.get("generated_text", "") if isinstance(generated, dict) else generated

    # Build markdown for full CV
    cv_md = f"""
# {full_name}
## {job_title}

{summary_text}
"""
    cv_html = markdown2.markdown(cv_md)

    st.header("🎉 Your AI-Generated CV")
    st.markdown(f"""
    <div style="
        background-color:#ffffff;
        padding:2.5rem;
        border-radius:15px;
        box-shadow:0 4px 20px rgba(0,0,0,0.1);
        font-family:'Segoe UI', sans-serif;
        line-height:1.6;
        margin-top:1rem;
    ">
        <div style="border-left:6px solid #2563eb; padding-left:15px; margin-bottom:20px;">
            {cv_html}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # -------------------------
    # Download button
    # -------------------------
    st.markdown("### 📥 Download your CV")
    st.download_button(
        label="💾 Download as PDF",
        data=cv_md.encode("utf-8"),
        file_name=f"{full_name.replace(' ', '_')}_AI_CV.txt",
        mime="text/plain"
    )
