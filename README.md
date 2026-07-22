# 🏥 Clinic Growth AI Agent

An AI-powered clinic lead qualification and outreach automation system built using **Python, Streamlit, LangChain, and Ollama (Llama 3.2)**.

The application helps clinics automatically analyze patient leads, classify them into **Hot, Warm, or Cold**, generate personalized outreach messages, and visualize lead analytics through an interactive dashboard.

---

## ✨ Features

* 🤖 AI-powered lead scoring
* 🔥 Hot / Warm / Cold lead classification
* 💬 Personalized WhatsApp & Email message generation
* 📊 Interactive Streamlit Dashboard
* 📈 Lead analytics & charts
* 📁 CSV export support
* 🦙 Local LLM using Ollama (Llama 3.2)
* 💰 No paid API required

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* LangChain
* Ollama
* Llama 3.2
* Pydantic

---

## 📂 Project Structure

```text
clinic-growth-ai-agent/
│
├── app.py
├── scoring_pipeline.py
├── outreach_pipeline.py
├── lead_analyzer.py
├── lead_collector.py
├── outreach_generator.py
├── exporter.py
├── report_generator.py
├── models.py
├── prompts.py
├── config.py
├── leads.csv
│
├── data/
│   ├── scored_leads.csv
│   └── outreach_ready.csv
│
├── reports/
├── tests/
└── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/ayyanxdev/clinic-growth-ai-agent.git
```

Move into the project:

```bash
cd clinic-growth-ai-agent
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it (Windows):

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

Run AI Lead Scoring:

```bash
python scoring_pipeline.py
```

Generate Outreach Messages:

```bash
python outreach_pipeline.py
```

Launch the Streamlit Dashboard:

```bash
streamlit run app.py
```

---

## 📊 Dashboard Features

* Total Leads
* Lead Source Analysis
* Hot / Warm / Cold Distribution
* AI Generated Outreach Messages
* Lead Insights
* CSV Export

---

## 💼 Real-World Use Cases

* Dental Clinics
* Medical Clinics
* Cosmetic Clinics
* Physiotherapy Centers
* Healthcare Practices

---

## 📸 Screenshots

---

## 🔮 Future Improvements

* Google Sheets Integration
* WhatsApp API Automation
* Email Automation
* Appointment Booking
* CRM Integration
* Multi-Clinic Support

---

## 👨‍💻 Author

**Ayyan Tech**

This project was built to demonstrate practical AI automation for clinic lead management using local LLMs and modern Python tools.
