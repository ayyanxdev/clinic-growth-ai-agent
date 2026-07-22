# outreach_generator.py
import json
import re
from langchain_ollama import ChatOllama
from prompts import OUTREACH_GENERATION_PROMPT
from models import OutreachLead, ScoredLead
from config import OLLAMA_MODEL, OLLAMA_TEMPERATURE

# Initialize Ollama model
llm = ChatOllama(
    model=OLLAMA_MODEL,
    temperature=OLLAMA_TEMPERATURE,
    num_predict=400
)

def _extract_json(text: str) -> dict:
    """Helper to extract JSON safely from LLM output"""
    if not text:
        return {}
    
    text_clean = text.strip()
    
    # Strip markdown markers
    if "```json" in text_clean:
        try:
            text_clean = text_clean.split("```json")[1].split("```")[0].strip()
        except IndexError:
            pass
    elif "```" in text_clean:
        try:
            text_clean = text_clean.split("```")[1].split("```")[0].strip()
        except IndexError:
            pass

    text_clean = text_clean.strip()

    try:
        return json.loads(text_clean)
    except json.JSONDecodeError:
        pass

    match = re.search(r'\{[\s\S]*\}', text_clean)
    if match:
        try:
            return json.loads(match.group(0))
        except Exception:
            pass
    return {}

def generate_outreach(scored_lead: ScoredLead) -> OutreachLead:
    """Generate customized email and WhatsApp scripts for a scored patient lead"""
    # Safe checks for attributes since scored_lead could be passed with dynamic structures
    name = getattr(scored_lead, "name", "Patient")
    
    # Determine service interest
    service = getattr(scored_lead, "service_interest", "Unknown")
    if service == "Unknown" or not service:
        service = "General Consultation"
        
    # Determine score category
    score_cat = "Warm"
    if hasattr(scored_lead, "score") and hasattr(scored_lead.score, "score_category"):
        score_cat = scored_lead.score.score_category
    elif hasattr(scored_lead, "lead_score"):
        score_cat = scored_lead.lead_score
        
    # Determine urgency level
    urgency = "Medium"
    if hasattr(scored_lead, "score") and hasattr(scored_lead.score, "urgency_level"):
        urgency = scored_lead.score.urgency_level
    elif hasattr(scored_lead, "urgency_level"):
        urgency = scored_lead.urgency_level
    elif hasattr(scored_lead, "urgency"):
        urgency = scored_lead.urgency

    # Determine score reason
    reason = "Automated campaign outreach"
    if hasattr(scored_lead, "score") and hasattr(scored_lead.score, "score_reason"):
        reason = scored_lead.score.score_reason
    elif hasattr(scored_lead, "score_reason"):
        reason = scored_lead.score_reason
    elif hasattr(scored_lead, "reason"):
        reason = scored_lead.reason

    prompt = OUTREACH_GENERATION_PROMPT.format(
        name=name,
        service_interest=service,
        score_category=score_cat,
        urgency_level=urgency,
        score_reason=reason
    )

    print(f"🤖 Generating outreach for {name}...")

    try:
        response = llm.invoke(prompt)
        data = _extract_json(response.content)
    except Exception as e:
        print(f"❌ LLM generation error: {e}")
        data = {}

    # Safe fallbacks if parsing failed
    subject = data.get("outreach_subject", f"{service} Consultation - Priority Schedule")
    message = data.get("outreach_message", f"Hi {name},\n\nWe would love to welcome you to our clinic for your {service} consultation. Our experts are ready to assist you.\n\nPlease reply to schedule your slot.")
    whatsapp = data.get("whatsapp_message", f"Hi {name}! 😊 Ready to schedule your {service} consultation? Let us know when you're free! 🏥")
    cta = data.get("call_to_action", "Book Appointment Now")
    tone = data.get("outreach_tone", "Empathetic & Professional")

    return OutreachLead(
        lead_id=getattr(scored_lead, "lead_id", None),
        name=name,
        phone=getattr(scored_lead, "phone", "N/A"),
        service_interest=service,
        lead_score=score_cat,
        outreach_subject=subject,
        outreach_message=message,
        whatsapp_message=whatsapp,
        call_to_action=cta,
        outreach_tone=tone
    )