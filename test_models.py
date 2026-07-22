from models import Lead

lead = Lead(
    lead_id=1,
    name="Ali Khan",
    phone="03001234567",
    email="ali@gmail.com",
    source="Facebook Ads",
    service_interest="Dental Implant",
    budget="High",
    urgency="Immediate",
    previous_contact="No",
    status="New"
)

print(lead)