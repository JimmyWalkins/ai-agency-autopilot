"""Outreach Module: Cold contact and AI responder for email and SMS.
Emphasizes compliance.
"""

import os
from typing import Dict
from twilio.rest import Client as TwilioClient
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
import openai  # or use xAI Grok API

# Load config
try:
    from config import *
except:
    from config.example import *

class Outreach:
    def __init__(self):
        self.twilio = TwilioClient(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN) if TWILIO_ACCOUNT_SID else None
        self.sendgrid = SendGridAPIClient(SENDGRID_API_KEY) if SENDGRID_API_KEY else None
        openai.api_key = OPENAI_API_KEY

    def send_email(self, to_email: str, subject: str, body: str, lead: Dict) -> bool:
        if not lead.get("consent_email", True):
            print("No email consent")
            return False
        # CAN-SPAM: add footer
        footer = f"\n\n---\n{AGENCY_NAME}\n{PHYSICAL_ADDRESS}\nUnsubscribe: reply STOP or click link"
        full_body = body + footer
        message = Mail(
            from_email=FROM_EMAIL,
            to_emails=to_email,
            subject=subject,
            plain_text_content=full_body
        )
        try:
            response = self.sendgrid.send(message)
            return response.status_code in [200, 202]
        except Exception as e:
            print(f"Email error: {e}")
            return False

    def send_sms(self, to_phone: str, body: str, lead: Dict) -> bool:
        if REQUIRE_SMS_CONSENT and not lead.get("consent_sms", False):
            print("BLOCKED: No SMS consent (TCPA compliance)")
            return False
        if not self.twilio:
            print("Twilio not configured")
            return False
        try:
            message = self.twilio.messages.create(
                body=body,
                from_=TWILIO_FROM_NUMBER,
                to=to_phone
            )
            return True
        except Exception as e:
            print(f"SMS error: {e}")
            return False

    def generate_ai_message(self, lead: Dict, channel: str = "email", context: str = "initial cold outreach") -> str:
        prompt = f"""You are a friendly marketing agency sales agent.
Lead: {lead['name']} from {lead['company']} ({lead['industry']}).
Generate a short, personalized {channel} message for {context}.
Focus on offering free website/ad preview. Keep it under 160 chars for SMS, professional for email.
Include call to action to reply or book call.
"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content.strip()
        except:
            return f"Hi {lead['name']}, we help {lead['industry']} businesses with AI-powered websites and ads. Want a free preview? Reply YES."

    def start_sequence(self, lead: Dict):
        # Initial email
        msg = self.generate_ai_message(lead, "email")
        self.send_email(lead["email"], f"Free AI Preview for {lead['company']}", msg, lead)
        # SMS only if consented
        if lead.get("consent_sms"):
            sms = self.generate_ai_message(lead, "sms")
            self.send_sms(lead["phone"], sms, lead)

    def handle_reply(self, lead: Dict, reply_text: str, channel: str) -> str:
        # AI responder
        prompt = f"Lead reply: {reply_text}. Generate helpful response offering more info or next steps for preview."
        # Similar OpenAI call
        return "Thanks for replying! Here's a preview link... [AI generated]"
