# scoring_pipeline.py

import pandas as pd
import os

from lead_analyzer import LeadAnalyzer


INPUT_FILE = "leads.csv"
OUTPUT_FILE = "data/scored_leads.csv"



def main():

    print("Loading leads...")


    df = pd.read_csv(
        INPUT_FILE,
        dtype={
            "phone": str
        }
    )


    print("Initializing AI analyzer...")


    analyzer = LeadAnalyzer()


    results = []


    print("Analyzing leads with AI...")


    for index,row in df.iterrows():


        print(
            f"[{index+1}/{len(df)}] Analyzing {row['name']}..."
        )


        lead = row.to_dict()


        # normalize fields

        lead["lead_id"] = index + 1


        lead["service_interest"] = lead.get(
            "enquiry",
            "Dental Consultation"
        )


        lead["budget"] = "Unknown"

        lead["urgency"] = "Unknown"

        lead["previous_contact"] = "No"

        lead["email"] = "Unknown"



        try:


            scored = analyzer.analyze_lead(
                lead
            )


            results.append({

                "lead_id":
                scored.lead_id,


                "name":
                scored.name,


                "phone":
                str(scored.phone),


                "email":
                scored.email,


                "source":
                scored.source,


                "inquiry":
                scored.inquiry,


                "date":
                scored.date,


                "service_interest":
                scored.service_interest,


                "budget":
                scored.budget,


                "urgency":
                scored.urgency,


                # Dashboard columns

                "score_category":
                scored.score.score_category,


                "lead_score":
                scored.score.score_category,


                "score_reason":
                scored.score.score_reason,


                "urgency_level":
                scored.score.urgency_level,


                "estimated_value":
                scored.score.estimated_value,


                "recommended_action":
                scored.score.recommended_action,


                "outreach_subject":
                scored.outreach.outreach_subject,


                "outreach_message":
                scored.outreach.outreach_message,


                "whatsapp_message":
                scored.outreach.whatsapp_message,


                "outreach_tone":
                scored.outreach.outreach_tone

            })


            print("✓ Completed")


        except Exception as e:


            print(
                f"❌ Failed: {e}"
            )



    print("Saving results...")


    os.makedirs(
        "data",
        exist_ok=True
    )


    final_df = pd.DataFrame(
        results
    )


    final_df.to_csv(
        OUTPUT_FILE,
        index=False
    )


    print()
    print(
        "✅ scored_leads.csv created successfully"
    )

    print(
        f"Saved: {OUTPUT_FILE}"
    )

    print(
        f"Total leads processed: {len(final_df)}"
    )



if __name__=="__main__":
    main()