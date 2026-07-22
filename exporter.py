# exporter.py
# Export utilities for outreach campaigns

import pandas as pd
import os
from datetime import datetime


def export_outreach_csv(outreach_df, output_path="data/outreach_ready.csv"):
    """Export outreach-ready leads to CSV"""
    os.makedirs("data", exist_ok=True)
    outreach_df.to_csv(output_path, index=False)
    return output_path


def export_by_score(scored_df, outreach_df, output_dir="data"):
    """Export separate CSVs for Hot, Warm, Cold leads"""
    os.makedirs(output_dir, exist_ok=True)
    paths = {}
    
    for score in ["Hot", "Warm", "Cold"]:
        mask = scored_df["lead_score"] == score
        leads = scored_df[mask]
        
        if len(leads) > 0:
            # Merge with outreach
            merged = leads.merge(
                outreach_df[["name", "outreach_message", "call_to_action"]],
                on="name",
                how="left"
            )
            
            path = f"{output_dir}/{score.lower()}_leads_outreach.csv"
            merged.to_csv(path, index=False)
            paths[score] = path
    
    return paths


def generate_whatsapp_links(outreach_df, phone_col="phone", message_col="outreach_message"):
    """Generate WhatsApp click-to-chat links"""
    links = []
    
    for _, row in outreach_df.iterrows():
        phone = str(row[phone_col]).replace("+", "").replace("-", "").replace(" ", "")
        message = str(row[message_col]).replace(" ", "%20")
        link = f"https://wa.me/{phone}?text={message}"
        links.append({
            "name": row["name"],
            "phone": row[phone_col],
            "whatsapp_link": link
        })
    
    return pd.DataFrame(links)


if __name__ == "__main__":
    # Test
    outreach = pd.read_csv("data/outreach_ready.csv")
    
    # Export
    path = export_outreach_csv(outreach)
    print(f"✅ Exported: {path}")
    
    # WhatsApp links
    wa_df = generate_whatsapp_links(outreach)
    wa_df.to_csv("data/whatsapp_links.csv", index=False)
    print(f"✅ WhatsApp links: data/whatsapp_links.csv")
    print(wa_df.head())