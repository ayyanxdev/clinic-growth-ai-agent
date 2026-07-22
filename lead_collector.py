import pandas as pd
from models import Lead


class LeadCollector:

    def __init__(self, csv_path):
        self.csv_path = csv_path


    def load_csv(self):

        return pd.read_csv(
            self.csv_path,
            dtype={
                "phone": str
            }
        )


    def clean_data(self, dataframe):

        dataframe = dataframe.drop_duplicates()

        dataframe = dataframe.fillna("Unknown")


        text_columns = [
            "name",
            "email",
            "source",
            "service_interest",
            "budget",
            "urgency",
            "previous_contact",
            "status"
        ]


        for column in text_columns:

            dataframe[column] = (
                dataframe[column]
                .astype(str)
                .str.strip()
            )


        return dataframe



    def save_cleaned_data(self, dataframe):

        output_path = "data/cleaned_leads.csv"

        dataframe.to_csv(
            output_path,
            index=False
        )

        print(
            f"Cleaned data saved: {output_path}"
        )



    def convert_to_leads(self, dataframe):

        leads = []


        for row in dataframe.to_dict(orient="records"):

            lead = Lead(**row)

            leads.append(lead)


        return leads



    def get_leads(self):

        dataframe = self.load_csv()

        dataframe = self.clean_data(dataframe)

        self.save_cleaned_data(dataframe)

        leads = self.convert_to_leads(dataframe)

# lead_collector.py
import pandas as pd
from models import Lead
class LeadCollector:
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
    def load_csv(self) -> pd.DataFrame:
        """Load leads from CSV file, ensuring phone numbers are treated as strings"""
        try:
            return pd.read_csv(self.csv_path, dtype={"phone": str})
        except FileNotFoundError:
            print(f"Error: {self.csv_path} not found. Returning empty DataFrame.")
            return pd.DataFrame()
    def clean_data(self, dataframe: pd.DataFrame) -> pd.DataFrame:
        """Clean and normalize dataframe, injecting default columns if they are missing"""
        if dataframe.empty:
            return dataframe
        # Remove duplicate records
        dataframe = dataframe.drop_duplicates()
        # Inject default values for missing schema columns
        default_schema = {
            "lead_id": None,
            "email": "Unknown",
            "inquiry": "None",
            "date": "Unknown",
            "service_interest": "Unknown",
            "budget": "Unknown",
            "urgency": "Unknown",
            "previous_contact": "No",
            "status": "New"
        }
        for col, default_val in default_schema.items():
            if col not in dataframe.columns:
                dataframe[col] = default_val
        # Mandatory columns check
        for col in ["name", "phone", "source"]:
            if col not in dataframe.columns:
                dataframe[col] = "Unknown"
        # List of columns to clean and strip
        text_columns = [
            "name",
            "email",
            "source",
            "inquiry",
            "date",
            "service_interest",
            "budget",
            "urgency",
            "previous_contact",
            "status"
        ]
        # Fill NaNs and strip strings
        for column in text_columns:
            if column in dataframe.columns:
                dataframe[column] = dataframe[column].fillna("Unknown").astype(str).str.strip()
        # Clean phone numbers (handle float conversions from pandas, spaces, symbols)
        def clean_phone(phone_val):
            if pd.isna(phone_val):
                return "Unknown"
            phone_str = str(phone_val).strip()
            if phone_str.endswith(".0"):
                phone_str = phone_str[:-2]
            return phone_str
        dataframe["phone"] = dataframe["phone"].apply(clean_phone)
        # Inject auto-incrementing lead_id if it's missing or null
        if "lead_id" not in dataframe.columns or dataframe["lead_id"].isnull().all():
            dataframe["lead_id"] = range(1, len(dataframe) + 1)
        else:
            dataframe["lead_id"] = dataframe["lead_id"].fillna(0).astype(int)
        return dataframe
    def save_cleaned_data(self, dataframe: pd.DataFrame):
        """Save the normalized and cleaned data back to disk"""
        output_path = "data/cleaned_leads.csv"
        dataframe.to_csv(output_path, index=False)
        print(f"Cleaned data saved: {output_path}")
    def convert_to_leads(self, dataframe: pd.DataFrame) -> list[Lead]:
        """Convert dataframe records to Lead Pydantic model objects"""
        leads = []
        for row in dataframe.to_dict(orient="records"):
            # Map lead_id safely
            lead_id_val = row.get("lead_id")
            if pd.isna(lead_id_val) or lead_id_val == 0:
                lead_id_val = None
            else:
                lead_id_val = int(lead_id_val)
            lead = Lead(
                lead_id=lead_id_val,
                name=row.get("name", "Unknown"),
                phone=row.get("phone", "Unknown"),
                email=row.get("email", "Unknown"),
                source=row.get("source", "Unknown"),
                inquiry=row.get("inquiry", "None"),
                date=row.get("date", "Unknown"),
                service_interest=row.get("service_interest", "Unknown"),
                budget=row.get("budget", "Unknown"),
                urgency=row.get("urgency", "Unknown"),
                previous_contact=row.get("previous_contact", "No"),
                status=row.get("status", "New")
            )
            leads.append(lead)
        return leads
    def get_leads(self) -> list[Lead]:
        """Orchestrate CSV loading, data cleaning, caching, and conversion"""
        dataframe = self.load_csv()
        if dataframe.empty:
            return []
        dataframe = self.clean_data(dataframe)
        self.save_cleaned_data(dataframe)
        leads = self.convert_to_leads(dataframe)
        return leads
        return leads