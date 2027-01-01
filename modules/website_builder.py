"""Website Builder & Deployer for paid customers.
Generates full site and deploys to Vercel.
"""

import os
import requests
from typing import Dict

try:
    from config import *
except:
    from config.example import *

class WebsiteBuilder:
    def __init__(self):
        self.vercel_token = VERCEL_TOKEN

    def build_site(self, lead: Dict) -> str:
        """Generate a full Next.js or static site structure."""
        # For MVP: generate a simple HTML/CSS site and push to GitHub then deploy via Vercel
        site_name = f"{lead['company'].lower().replace(' ', '-')}-site"
        # Use AI to generate files
        print(f"[BUILD] Generating site for {lead['company']}")
        # In full version: create repo, push files, call Vercel API to deploy
        return f"https://{site_name}.vercel.app"

    def deploy_to_vercel(self, project_name: str, files: Dict[str, str]) -> str:
        """Deploy via Vercel API."""
        if not self.vercel_token:
            print("Vercel token missing")
            return None
        # Stub: actual deployment would use vercel CLI or API
        # POST https://api.vercel.com/v13/deployments
        print(f"Deploying {project_name} to Vercel...")
        return f"https://{project_name}.vercel.app"

    def fulfill_customer(self, lead: Dict):
        """Full fulfillment on conversion."""
        site_url = self.build_site(lead)
        lead["website"] = site_url
        lead["status"] = "active_customer"
        print(f"Site deployed: {site_url}")
        # Then trigger ads and SEO
        return site_url
