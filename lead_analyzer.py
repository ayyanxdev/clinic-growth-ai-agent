# lead_analyzer.py

import json
import re
import pandas as pd

from typing import Dict, Any, List

from langchain_ollama import ChatOllama

from models import (
    LeadScore,
    OutreachMessage,
    ScoredLead
)

from prompts import (
    LEAD_SCORING_PROMPT,
    OUTREACH_GENERATION_PROMPT
)


class LeadAnalyzer:


    def __init__(self, model="llama3.2:3b"):

        self.llm = ChatOllama(
            model=model,
            temperature=0.2,
            num_predict=500
        )


    def extract_json(self, text):

        if not text:
            return {}

        try:
            return json.loads(text)

        except:

            match = re.search(
                r"\{.*\}",
                text,
                re.DOTALL
            )

            if match:

                try:
                    return json.loads(match.group())

                except:
                    pass

        return {}



    def calculate_priority(self, service):

        service = str(service).lower()


        hot_services = [
            "implant",
            "root canal",
            "wisdom tooth",
            "extraction",
            "surgery"
        ]


        warm_services = [
            "braces",
            "whitening",
            "cosmetic",
            "veneers"
        ]


        if any(
            x in service
            for x in hot_services
        ):

            return "Hot", "High"


        elif any(
            x in service
            for x in warm_services
        ):

            return "Warm", "Medium"


        return "Cold", "Low"



    def analyze_lead(
        self,
        lead_dict: Dict[str, Any]
    ):


        # -------- SAFE DATA EXTRACTION --------

        name = lead_dict.get(
            "name",
            "Patient"
        )


        phone = str(
            lead_dict.get(
                "phone",
                ""
            )
        )


        service = (
            lead_dict.get("service_interest")
            or
            lead_dict.get("enquiry")
            or
            "Dental Consultation"
        )


        email = lead_dict.get(
            "email",
            "Unknown"
        )


        source = lead_dict.get(
            "source",
            "Unknown"
        )


        budget = lead_dict.get(
            "budget",
            "Unknown"
        )


        previous_contact = lead_dict.get(
            "previous_contact",
            "No"
        )


        date = lead_dict.get(
            "date",
            ""
        )


        # -------- RULE BASED SCORE --------

        category, urgency = self.calculate_priority(
            service
        )



        # -------- AI REASON --------


        try:

            prompt = LEAD_SCORING_PROMPT.format(
                name=name,
                service_interest=service,
                inquiry=service,
                source=source,
                budget=budget,
                urgency=urgency
            )


            response = self.llm.invoke(
                prompt
            )


            ai_result = self.extract_json(
                response.content
            )


        except Exception:

            ai_result = {}



        score = LeadScore(

            score_category=category,

            score_reason=ai_result.get(
                "score_reason",
                f"{service} classified as {category} priority."
            ),

            urgency_level=urgency,

            estimated_value=(
                "High"
                if category=="Hot"
                else "Medium"
            ),

            recommended_action=(
                "Call patient immediately"
                if category=="Hot"
                else "Follow up"
            )
        )



        # -------- OUTREACH --------


        try:

            outreach_prompt = OUTREACH_GENERATION_PROMPT.format(

                name=name,

                service_interest=service,

                score_category=category,

                urgency_level=urgency,

                score_reason=score.score_reason

            )


            outreach_response = self.llm.invoke(
                outreach_prompt
            )


            outreach_data = self.extract_json(
                outreach_response.content
            )


        except Exception:

            outreach_data = {}



        outreach = OutreachMessage(

            outreach_subject=outreach_data.get(
                "outreach_subject",
                "Dental Consultation"
            ),


            outreach_message=outreach_data.get(
                "outreach_message",
                f"Hello {name}, we received your inquiry about {service}."
            ),


            whatsapp_message=outreach_data.get(
                "whatsapp_message",
                f"Hi {name}! Would you like to book your {service} consultation?"
            ),


            call_to_action="Book Appointment",

            outreach_tone="Professional"

        )



        # -------- FINAL OBJECT --------


        return ScoredLead(

            lead_id=lead_dict.get(
                "lead_id",
                0
            ),

            name=name,

            phone=phone,

            email=email,

            source=source,

            inquiry=service,

            date=date,

            service_interest=service,

            budget=budget,

            urgency=urgency,

            previous_contact=previous_contact,

            status="New",

            score=score,

            outreach=outreach
        )



    def analyze_all(
        self,
        leads_df: pd.DataFrame
    ) -> List[ScoredLead]:


        results=[]


        for i,row in leads_df.iterrows():

            results.append(
                self.analyze_lead(
                    row.to_dict()
                )
            )


        return results