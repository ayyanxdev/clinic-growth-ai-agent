from models import ScoredLead
from outreach_generator import generate_outreach



lead = ScoredLead(

    lead_id=1,
    name="Ali Khan",
    phone="03001234567",
    service_interest="Dental Implant",
    lead_score="Hot",
    reason="High budget and immediate treatment need"

)



result = generate_outreach(lead)



print(result)