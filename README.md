# AI Marketing Agency Autopilot

Automated system for running a marketing agency on autopilot.

## Features
- Lead generation (import/enrich)
- Compliant cold outreach (email + SMS with consent checks)
- AI agent for generating asset previews (website mockups, ad creatives)
- On conversion to paid customer: auto-build & deploy websites (Vercel), setup Google/Facebook ads placeholders, local SEO tasks

## Legal Compliance (CRITICAL)
- **SMS (TCPA)**: Marketing SMS requires prior express written consent. Pure cold SMS without consent is illegal and can result in $500-$1,500 per message lawsuits. This system includes consent checks. Use only for opted-in leads.
- **Email (CAN-SPAM)**: Cold email allowed with clear identification, physical address, and working opt-out. Honor unsubscribes promptly.
- Always consult a lawyer. This is not legal advice.

## Setup
1. `pip install -r requirements.txt`
2. Copy `config.example.py` to `config.py` and fill API keys (Twilio, SendGrid, OpenAI, Vercel, etc.)
3. Run `python main.py`

## Tech Stack
- Python + FastAPI (for webhooks)
- Twilio for SMS
- SendGrid/SMTP for email
- OpenAI / Grok for AI agents
- Vercel for site deployment
- Placeholders for Google Ads API, Meta Ads API, local SEO (Google Business Profile)

## Architecture
1. Lead Gen → CRM (SQLite/JSON for MVP)
2. Outreach sequences with AI responder
3. AI Preview Agent generates mockups and sends to lead
4. On payment (webhook) → Fulfillment Agent builds site, deploys, launches ads, optimizes SEO

See modules/ for details.
