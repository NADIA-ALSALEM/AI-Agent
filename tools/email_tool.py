from crewai.tools import tool
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@tool
def send_email_report(report_content: str, subject: str = "Employee Performance Analysis Report") -> str:
    """
    Send a report via email using Gmail SMTP. 
    Use this tool when you need to email reports or summaries.
    
    Args:
        report_content: The text content of the report to send
        subject: Email subject line (default: "Employee Performance Analysis Report")
        
    Returns:
        Success message with recipient info or error details
    """
    try:
        # Get credentials from environment variables
        sender_email = os.getenv("SENDER_EMAIL")
        sender_password = os.getenv("SENDER_PASSWORD")
        recipient_email = "nadia.hussein.alsalem@gmail.com"  # Default recipient
        
        # Validate credentials exist
        if not sender_email or not sender_password:
            return "Error: Email credentials not configured. Please set SENDER_EMAIL and SENDER_PASSWORD in .env file"
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        
        # Add report content as plain text
        msg.attach(MIMEText(report_content, 'plain', 'utf-8'))
        
        # Connect to Gmail SMTP server and send
        print(f"\n[Email Tool] Connecting to smtp.gmail.com:465...")
        print(f"[Email Tool] Sending from: {sender_email}")
        print(f"[Email Tool] Sending to: {recipient_email}")
        
        with smtplib.SMTP_SSL('smtp.gmail.com', 465, timeout=10) as server:
            # Set debug level for visibility
            server.set_debuglevel(1)
            
            # Login
            print(f"[Email Tool] Logging in...")
            server.login(sender_email, sender_password)
            
            # Send email
            print(f"[Email Tool] Sending email...")
            text = msg.as_string()
            server.sendmail(sender_email, recipient_email, text)
            
            print(f"[Email Tool] Email sent successfully!")
        
        return f"✓ Email sent successfully!\n" \
               f"To: {recipient_email}\n" \
               f"Subject: {subject}\n" \
               f"Content: {len(report_content)} characters\n" \
               f"Status: Delivered via Gmail SMTP"
        
    except smtplib.SMTPAuthenticationError:
        return "Error: SMTP Authentication failed. Please check your email credentials (SENDER_EMAIL and SENDER_PASSWORD in .env)"
    except smtplib.SMTPConnectError:
        return "Error: Failed to connect to Gmail SMTP server (smtp.gmail.com:465). Check your internet connection."
    except smtplib.SMTPServerDisconnected:
        return "Error: SMTP server disconnected unexpectedly. Please try again."
    except smtplib.SMTPRecipientsRefused:
        return f"Error: Email recipient refused: {recipient_email}"
    except smtplib.SMTPException as e:
        return f"Error: SMTP error occurred: {str(e)}"
    except Exception as e:
        return f"Error sending email: {str(e)}"


# Alternative version with attachment support
"""
@tool
def send_email_with_attachment(report_content: str, attachment_path: str, subject: str) -> str:
    \"\"\"
    Send email with file attachment.
    
    Args:
        report_content: Email body text
        attachment_path: Path to file to attach
        subject: Email subject
        
    Returns:
        Success or error message
    \"\"\"
    try:
        sender_email = os.getenv("SENDER_EMAIL")
        sender_password = os.getenv("SENDER_PASSWORD")
        recipient_email = "nadiaalsalem03@gmail.com"
        
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(report_content, 'plain', 'utf-8'))
        
        # Attach file
        if os.path.exists(attachment_path):
            with open(attachment_path, 'rb') as f:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(attachment_path)}')
                msg.attach(part)
        
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, msg.as_string())
        
        return f"✓ Email with attachment sent successfully to {recipient_email}"
        
    except Exception as e:
        return f"Error: {str(e)}"
"""
