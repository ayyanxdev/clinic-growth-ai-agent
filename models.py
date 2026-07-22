# models.py
from pydantic import BaseModel, Field
from typing import Optional

class Lead(BaseModel):
    lead_id: Optional[int] = None
    name: str
    phone: str
    email: Optional[str] = "Unknown"
    source: str
    inquiry: Optional[str] = "None"
    date: Optional[str] = None
    service_interest: Optional[str] = "Unknown"
    budget: Optional[str] = "Unknown"
    urgency: Optional[str] = "Unknown"
    previous_contact: Optional[str] = "No"
    status: Optional[str] = "New"

class LeadScore(BaseModel):
    score_category: str = Field(..., description="Hot, Warm, or Cold")
    score_reason: str = Field(..., description="Detailed medical and business reasoning")
    urgency_level: str = Field(..., description="High, Medium, or Low")
    estimated_value: str = Field(..., description="High, Medium, or Low")
    recommended_action: str = Field(..., description="Specific next steps for staff")

class OutreachMessage(BaseModel):
    outreach_subject: str
    outreach_message: str
    whatsapp_message: str
    call_to_action: str
    outreach_tone: str

class ScoredLead(BaseModel):
    lead_id: Optional[int] = None
    name: str
    phone: str
    email: Optional[str] = "Unknown"
    source: str
    inquiry: Optional[str] = "None"
    date: Optional[str] = None
    service_interest: Optional[str] = "Unknown"
    budget: Optional[str] = "Unknown"
    urgency: Optional[str] = "Unknown"
    previous_contact: Optional[str] = "No"
    status: Optional[str] = "New"
    score: LeadScore
    outreach: OutreachMessage

    def to_dict(self) -> dict:
        return {
            "lead_id": self.lead_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "source": self.source,
            "inquiry": self.inquiry,
            "date": self.date,
            "service_interest": self.service_interest,
            "budget": self.budget,
            "urgency": self.urgency,
            "previous_contact": self.previous_contact,
            "status": self.status,
            "lead_score": self.score.score_category,
            "score_reason": self.score.score_reason,
            "urgency_level": self.score.urgency_level,
            "estimated_value": self.score.estimated_value,
            "recommended_action": self.score.recommended_action,
            "outreach_subject": self.outreach.outreach_subject,
            "outreach_message": self.outreach.outreach_message,
            "whatsapp_message": self.outreach.whatsapp_message,
            "call_to_action": self.outreach.call_to_action,
            "outreach_tone": self.outreach.outreach_tone,
        }

class OutreachLead(BaseModel):
    lead_id: Optional[int] = None
    name: str
    phone: str
    service_interest: Optional[str] = "Unknown"
    lead_score: str
    outreach_subject: str
    outreach_message: str
    whatsapp_message: str
    call_to_action: str
    outreach_tone: str