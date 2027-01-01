"""Main orchestrator for the AI Marketing Agency.
"""

from modules.lead_generator import LeadGenerator
from modules.outreach import Outreach
from modules.ai_agent import AIPreviewAgent
from modules.website_builder import WebsiteBuilder
from modules.ads_seo import AdsSEOAutopilot
import time

def main():
    print("=== AI Marketing Agency Autopilot ===")
    lg = LeadGenerator()
    outreach = Outreach()
    preview_agent = AIPreviewAgent()
    website = WebsiteBuilder()
    ads_seo = AdsSEOAutopilot()

    # Example flow
    # 1. Import leads (or use your existing lead generator)
    # lg.import_csv("data/leads_sample.csv")

    new_leads = lg.get_new_leads()
    for lead in new_leads[:5]:  # Process a few
        print(f"\nProcessing lead: {lead['name']} - {lead['company']}")
        
        # Outreach
        outreach.start_sequence(lead)
        lead["status"] = "contacted"
        
        # Generate preview
        preview_path = preview_agent.generate_website_preview(lead)
        if preview_path:
            lead["preview_url"] = preview_path
            # Send preview via email
            outreach.send_email(lead["email"], "Your Free Website Preview", f"Check out your AI-generated preview: {preview_path}", lead)
        
        lg.save_leads()
        time.sleep(1)  # Rate limit

    print("\n=== For converted customers ===")
    # Simulate conversion
    for lead in lg.leads:
        if lead.get("converted"):
            website.fulfill_customer(lead)
            ads_seo.full_autopilot(lead)

    print("Done. Check data/leads.json and previews/")

if __name__ == "__main__":
    main()
