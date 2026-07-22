# create_leads.py
# Run this once to generate realistic clinic leads

import csv
import os

# Create data folder if missing
os.makedirs("data", exist_ok=True)

leads = [
    {"name": "Ahmed Khan", "phone": "+92-300-1234567", "source": "Facebook Ad", "inquiry": "Looking for dental implant. Pain in lower jaw for 2 weeks.", "date": "2026-07-15"},
    {"name": "Fatima Bibi", "phone": "+92-321-9876543", "source": "Website Form", "inquiry": "Need physiotherapy for back pain after accident. Urgent.", "date": "2026-07-16"},
    {"name": "Usman Ali", "phone": "+92-333-4567890", "source": "Walk-in", "inquiry": "General checkup. No specific issues. Annual routine.", "date": "2026-07-14"},
    {"name": "Sana Malik", "phone": "+92-345-1122334", "source": "Instagram", "inquiry": "Teeth whitening consultation. Want before Eid.", "date": "2026-07-17"},
    {"name": "Bilal Ahmed", "phone": "+92-312-5566778", "source": "Referral", "inquiry": "Root canal needed. Severe pain. Can come tomorrow.", "date": "2026-07-18"},
    {"name": "Ayesha Tariq", "phone": "+92-334-8899001", "source": "Facebook Ad", "inquiry": "Child dental checkup. 6 year old. First visit.", "date": "2026-07-12"},
    {"name": "Hamza Sheikh", "phone": "+92-302-3344556", "source": "Website Form", "inquiry": "Knee physiotherapy. Sports injury. Need 2x per week.", "date": "2026-07-19"},
    {"name": "Maria Qureshi", "phone": "+92-346-7788990", "source": "Google Search", "inquiry": "Skin allergy treatment. Recurring rashes. Tried 2 doctors.", "date": "2026-07-11"},
    {"name": "Imran Haider", "phone": "+92-315-2233445", "source": "Walk-in", "inquiry": "Just browsing. Maybe dental cleaning next month.", "date": "2026-07-20"},
    {"name": "Zara Iqbal", "phone": "+92-347-6677882", "source": "Instagram", "inquiry": "Braces consultation. Age 22. Budget conscious.", "date": "2026-07-13"},
    {"name": "Tariq Mehmood", "phone": "+92-301-4455667", "source": "Referral", "inquiry": "Diabetes management. Needs regular follow-ups. Reliable patient.", "date": "2026-07-15"},
    {"name": "Nadia Hussain", "phone": "+92-348-9900112", "source": "Facebook Ad", "inquiry": "Facial aesthetics. Botox inquiry. Price sensitive.", "date": "2026-07-18"},
]

with open("data/leads.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "phone", "source", "inquiry", "date"])
    writer.writeheader()
    writer.writerows(leads)

print(f"✅ Created data/leads.csv with {len(leads)} leads")