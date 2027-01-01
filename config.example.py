import os
from dotenv import load_dotenv

load_dotenv()

# API Keys - fill these
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER", "")
SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY", "")
FROM_EMAIL = os.getenv("FROM_EMAIL", "agency@example.com")
VERCEL_TOKEN = os.getenv("VERCEL_TOKEN", "")
GOOGLE_ADS_CUSTOMER_ID = os.getenv("GOOGLE_ADS_CUSTOMER_ID", "")
META_ACCESS_TOKEN = os.getenv("META_ACCESS_TOKEN", "")

# Compliance
REQUIRE_SMS_CONSENT = True  # Always True for marketing
AGENCY_NAME = "Your AI Marketing Agency"
PHYSICAL_ADDRESS = "123 Main St, City, ST 12345"
