"""AI Agent for building asset previews for potential customers.
Generates website mockups, ad creatives, SEO outlines.
"""

import os
from typing import Dict
import openai

try:
    from config import *
except:
    from config.example import *

class AIPreviewAgent:
    def __init__(self):
        openai.api_key = OPENAI_API_KEY

    def generate_website_preview(self, lead: Dict) -> str:
        """Generate HTML preview or description of a website for the lead's business."""
        prompt = f"""Generate a simple, modern HTML preview page for a local {lead['industry']} business named {lead['company']}.
Include: hero section, services, contact form, local SEO elements (NAP, schema).
Make it visually appealing with Tailwind-like classes or inline CSS.
Return only the HTML.
"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}]
            )
            html = response.choices[0].message.content
            # Save to file
            filename = f"previews/{lead['id']}_preview.html"
            os.makedirs("previews", exist_ok=True)
            with open(filename, "w") as f:
                f.write(html)
            return filename
        except Exception as e:
            print(f"Preview error: {e}")
            return None

    def generate_ad_creatives(self, lead: Dict) -> Dict:
        """Generate ad copy and image prompts for Google/Facebook."""
        prompt = f"Generate 3 Google Ads headlines and 2 descriptions for {lead['company']}, a {lead['industry']} business. Also 3 Facebook ad primary texts. Focus on local, high-converting."
        # Call AI
        return {
            "google_headlines": ["Best Local Service", "Call Now for Free Quote", "Trusted by Neighbors"],
            "facebook_texts": ["Transform your business with AI marketing!", "..."]
        }

    def generate_seo_plan(self, lead: Dict) -> str:
        """Local SEO task list."""
        return f"1. Optimize Google Business Profile for {lead['company']}\n2. Build citations\n3. Create location pages\n4. Schema markup\n5. Review generation strategy"
