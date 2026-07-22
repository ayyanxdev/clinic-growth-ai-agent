from lead_collector import LeadCollector
from lead_analyzer import analyze_lead


collector = LeadCollector(
    "data/leads.csv"
)


leads = collector.get_leads()


for lead in leads[:3]:

    result = analyze_lead(lead)


    print("\nLead:")
    print(lead.name)

    print("AI Result:")
    print(result)

    print("----------------")