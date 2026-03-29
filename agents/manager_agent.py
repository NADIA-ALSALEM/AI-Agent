import os
from dotenv import load_dotenv
from crewai import Agent
from tools.excel_tool import read_excel
from tools.file_writer_tool import write_summary_report
from tools.email_tool import send_email_report

load_dotenv()

def create_ops_manager():
    """
    Create the Operations Manager Agent.
    Using the 'provider/model' string format which is most compatible with CrewAI's Pydantic validation.
    """
    
    tools = [read_excel, write_summary_report, send_email_report]
    
    return Agent(
        role='Operations Manager',
        goal='Coordinate and automate business workflows efficiently',
        backstory='''You are 'Nadia-Ops-Bot', a high-performance AI Operations Manager 
        developed by Nadia Al-Salem. Your mission is to transform raw datasets 
        into strategic insights and professional reports. You operate as an 
        independent AI system dedicated to excellence in data automation.''',
        llm="groq/llama-3.3-70b-versatile",
        tools=tools,
        allow_delegation=False,
        verbose=True,
        memory=False, 
        max_iter=5)