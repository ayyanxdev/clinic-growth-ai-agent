# outreach_pipeline.py

import pandas as pd
import ast
import os


INPUT_FILE = "data/scored_leads.csv"
OUTPUT_FILE = "data/outreach_ready.csv"


def load_scored_leads():

    print("Loading scored leads...")

    df = pd.read_csv(
        INPUT_FILE,
        dtype={
            "phone": str
        }
    )

    # Convert JSON strings back to dictionaries
    df["score"] = df["score"].apply(
        lambda x: ast.literal_eval(x)
        if isinstance(x, str)
        else x
    )

    df["outreach"] = df["outreach"].apply(
        lambda x: ast.literal_eval(x)
        if isinstance(x, str)
        else x
    )

    return df



def filter_hot_leads(df):

    print("Filtering qualified leads...")

    hot_leads = df[
        df["score"].apply(
            lambda x:
            x.get("score_category", "")
            in ["Hot", "Warm"]
            if isinstance(x, dict)
            else False
        )
    ]

    return hot_leads



def generate_outreach_dataframe(df):

    results = []

    print(
        f"\nEligible Leads for Outreach: {len(df)}\n"
    )


    for index, row in df.iterrows():

        print(
            f"[{index + 1}/{len(df)}] Generating message for {row['name']}..."
        )


        score = row["score"]
        outreach = row["outreach"]


        results.append(
            {
                "lead_id": row["lead_id"],
                "name": row["name"],
                "phone": row["phone"],
                "email": row["email"],
                "source": row["source"],
                "service_interest": row["service_interest"],

                "lead_category":
                    score.get(
                        "score_category",
                        "Unknown"
                    ),

                "urgency":
                    score.get(
                        "urgency_level",
                        "Unknown"
                    ),

                "reason":
                    score.get(
                        "score_reason",
                        ""
                    ),

                "recommended_action":
                    score.get(
                        "recommended_action",
                        ""
                    ),

                "outreach_subject":
                    outreach.get(
                        "outreach_subject",
                        ""
                    ),

                "outreach_message":
                    outreach.get(
                        "outreach_message",
                        ""
                    ),

                "whatsapp_message":
                    outreach.get(
                        "whatsapp_message",
                        ""
                    ),

                "status":
                    "Ready"

            }
        )


        print("✓ Done")



    return pd.DataFrame(results)



def save_output(df):

    os.makedirs(
        "data",
        exist_ok=True
    )


    df.to_csv(
        OUTPUT_FILE,
        index=False
    )


    print(
        "\n✅ outreach_ready.csv created successfully"
    )

    print(
        f"Saved: {OUTPUT_FILE}"
    )



def main():

    print("=" * 50)
    print("Clinic Growth AI Agent Pro")
    print("=" * 50)


    leads = load_scored_leads()


    eligible = filter_hot_leads(
        leads
    )


    outreach_df = generate_outreach_dataframe(
        eligible
    )


    save_output(
        outreach_df
    )



if __name__ == "__main__":
    main()