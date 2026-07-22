# config.py
# Configuration for Clinic Growth AI Agent Pro

import os
from dotenv import load_dotenv

load_dotenv()

# AI Model Settings
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
OLLAMA_TEMPERATURE = float(os.getenv("OLLAMA_TEMPERATURE", "0.3"))

# File Paths
DATA_DIR = "data"
REPORTS_DIR = "reports"
LEADS_CSV = f"{DATA_DIR}/leads.csv"
SCORED_CSV = f"{DATA_DIR}/scored_leads.csv"
OUTREACH_CSV = f"{DATA_DIR}/outreach_ready.csv"

# Scoring Weights (for future enhancement)
URGENCY_WEIGHT = 0.4
VALUE_WEIGHT = 0.3
SOURCE_WEIGHT = 0.3

# Outreach Settings
MAX_MESSAGE_LENGTH = 300
DEFAULT_CTA = "Reply to schedule your appointment"

# Clinic Info (customize for client)
CLINIC_NAME = "Your Clinic"
CLINIC_PHONE = "+92-XXX-XXXXXXX"
CLINIC_ADDRESS = "Your Clinic Address"

# Freelancer Portfolio
PORTFOLIO_GITHUB = "https://github.com/ayyanxdev"
PORTFOLIO_LINKEDIN = "https://www.linkedin.com/in/syed-ayyan-haider/?isSelfProfile=true"