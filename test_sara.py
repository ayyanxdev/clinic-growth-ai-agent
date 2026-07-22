from lead_collector import LeadCollector
from lead_analyzer import analyze_lead


collector = LeadCollector(
    "data/leads.csv"
)


leads = collector.get_leads()


sara = leads[1]


print("Testing lead:")
print(sara)


result = analyze_lead(sara)


print("\nAI Result:")
print(result)