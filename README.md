# 🤖 Nadia-Ops-Bot: Autonomous Data Operations Agent

An autonomous AI-powered system designed to bridge the gap between raw data and executive decision-making. Developed by Nadia Al-Salem, this project leverages multi-agent orchestration to automate the entire lifecycle of data extraction, strategic analysis, and professional communication.

---

## 🚀 Overview

Nadia-Ops-Bot is not just a chatbot; it's a functional AI Operations Agent. It automates the process of reading complex Excel datasets, performing deep-dive performance audits, and generating high-level business memos delivered directly to stakeholders via email.

---

## 🛠️ Tech Stack

- **Orchestration:** CrewAI (Agentic workflow management)  
- **LLM:** Llama 3.3-70B (via Groq for high-speed inference)  
- **Interface:** Streamlit (Custom dark-themed UI)  
- **Data Handling:** Python (Pandas & OpenPyXL)  
- **Communication:** SMTP (Gmail integration)  

---

## ⚙️ How it Works

1. **Extraction:**  
   The agent uses a custom Python tool to parse `valuable_data.xlsx`.

2. **Strategic Analysis:**  
   The "Brain" (Llama 3.3) analyzes metrics like Success Rates, Task Complexity, and Department Efficiency.

3. **Documentation:**  
   Insights are formatted into a professional text-based report and saved locally.

4. **Dispatch:**  
   The final report is emailed to the manager using an automated SMTP tool.

---

## 💻 Project Structure

```bash
AI_Operations_Agent/
├── agents/
│   └── manager_agent.py    # Core Agent logic and persona
├── tools/
│   ├── excel_tool.py       # Excel reading functionality
│   ├── file_writer_tool.py # Documentation logic
│   └── email_tool.py       # SMTP email dispatch
├── app.py                  # Streamlit UI dashboard
├── main.py                 # Backend workflow execution
└── valuable_data.xlsx      # Input dataset
```

## Complete Automation Workflow

### Execution Flow:

```
┌─────────────────────────────────────┐
│  START: python main.py              │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│  STEP 1: read_excel("data.xlsx")    │
│  - Load employee data               │
│  - Analyze Task Count column        │
│  - Identify top performer           │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│  STEP 2: write_summary_report()     │
│  - Create professional summary      │
│  - Include analysis findings        │
│  - Save to summary_report.txt       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│  STEP 3: send_email_report()        │
│  - Connect to smtp.gmail.com:465    │
│  - Authenticate with app password   │
│  - Send to nadiaalsalem03@gmail.com │
│  - Confirm delivery                 │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│  FINAL OUTPUT:                      │
│  ✓ Top employee identified          │
│  ✓ Report saved to disk             │
│  ✓ Email sent successfully          │
└─────────────────────────────────────┘
```

---
## 🎨 User Interface

The project' user interface built with Streamlit, allowing users to trigger the entire AI workflow with a single click and view real-time execution logs.