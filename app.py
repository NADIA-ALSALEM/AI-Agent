import streamlit as st
from main import main as run_agent_workflow
import os

# Page configuration
st.set_page_config(page_title="Nadia-Ops-Bot | AI Dashboard", page_icon="🤖", layout="centered")

st.markdown("""
    <style>
    .stApp {
        background-color: #f0f2f6;
    }
    
    .report-box {
        padding: 20px;
        border-radius: 15px;
        background-color: #ffffff;
        border-left: 5px solid #008080;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }

    .stButton>button {
        background-color: #008080;
        color: white;
        border-radius: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and description
st.title("🤖 Nadia-Ops-Bot")
st.subheader("AI-Powered Data Automation & Reporting")
st.write("Developed by: **Nadia Al-Salem**")

st.divider()

# File upload or confirmation section
st.info("💡 This AI agent is currently set up to analyze the 'valuable_data.xlsx' file located in the project directory.")

# Run button
if st.button("🚀 Run Automation Workflow"):
    with st.status("AI Agent is working...", expanded=True) as status:
        st.write("🔍 Extracting data from Excel...")
        st.write("🧠 Performing strategic analysis...")
        st.write("📝 Generating professional memo...")
        st.write("📧 Sending email to your inbox...")
        
        try:
            # Running the original code
            run_agent_workflow()
            status.update(label="✅ Workflow Completed Successfully!", state="complete", expanded=False)
            st.success("The report has been generated and emailed!")
        except Exception as e:
            status.update(label="❌ Error Occurred", state="error")
            st.error(f"Details: {str(e)}")

# Display the report content if found
st.divider()
if os.path.exists("summary_report.txt"):
    with st.expander("📄 View Latest Generated Report"):
        with open("summary_report.txt", "r", encoding="utf-8") as f:
            report_content = f.read()
            st.markdown(f"<pre class='report-box' style='white-space: pre-wrap;'>{report_content}</pre>", unsafe_allow_html=True)
            
            st.download_button(
                label="📥 Download Report as TXT",
                data=report_content,
                file_name="Nadia_Ops_Report.txt",
                mime="text/plain"
            )

# Footer
st.markdown("<br><hr><center>Nadia-Ops-Bot v1.0 | Built with CrewAI & Streamlit</center>", unsafe_allow_html=True)