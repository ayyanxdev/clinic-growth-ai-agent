from lead_collector import LeadCollector


collector = LeadCollector(
    "data/leads.csv"
)


leads = collector.get_leads()


print("Total Leads:", len(leads))


for lead in leads[:3]:
    print(lead)
    print("----------------")