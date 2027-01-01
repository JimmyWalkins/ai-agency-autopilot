"""Lead Generator Module
Supports CSV import, basic enrichment, and stubs for scraping (use with caution & compliance).
"""

import csv
import json
from typing import List, Dict
import requests

class LeadGenerator:
    def __init__(self, db_path: str = "data/leads.json"):
        self.db_path = db_path
        self.leads = self._load_leads()

    def _load_leads(self) -> List[Dict]:
        try:
            with open(self.db_path, 'r') as f:
                return json.load(f)
        except:
            return []

    def save_leads(self):
        with open(self.db_path, 'w') as f:
            json.dump(self.leads, f, indent=2)

    def import_csv(self, filepath: str) -> int:
        """Import leads from CSV. Expected columns: name, email, phone, company, industry, consent_sms (true/false), consent_email"""
        count = 0
        with open(filepath, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                lead = {
                    "id": len(self.leads) + 1,
                    "name": row.get("name", ""),
                    "email": row.get("email", ""),
                    "phone": row.get("phone", ""),
                    "company": row.get("company", ""),
                    "industry": row.get("industry", "local business"),
                    "status": "new",
                    "consent_sms": row.get("consent_sms", "false").lower() == "true",
                    "consent_email": row.get("consent_email", "true").lower() == "true",
                    "notes": "",
                    "preview_url": None,
                    "converted": False
                }
                self.leads.append(lead)
                count += 1
        self.save_leads()
        return count

    def enrich_lead(self, lead_id: int, data: Dict):
        for lead in self.leads:
            if lead["id"] == lead_id:
                lead.update(data)
                break
        self.save_leads()

    def get_new_leads(self) -> List[Dict]:
        return [l for l in self.leads if l["status"] == "new"]

    # Stub for AI-powered lead scraping (e.g., Google Maps, directories) - implement with APIs like SerpAPI
    def generate_leads_from_search(self, query: str, location: str, limit: int = 10) -> List[Dict]:
        print(f"[STUB] Would search for {query} in {location}")
        # In production: use Google Places API, SerpAPI, etc.
        return []
