# Hospitality Sales Automation

A GitHub-ready portfolio project for **small hotels and guesthouses** to automate inbound inquiries, qualify leads, generate quote-ready summaries, and trigger follow-ups.

## Why this project exists

Small hospitality businesses often lose bookings because inquiries arrive across multiple channels, response times are slow, and staff do repetitive manual work.

This MVP solves that by providing:
- **Lead intake API** for website forms, WhatsApp/Zapier/n8n, or OTA-style inquiries
- **AI qualification** of guest requests
- **Offer summary generation** for staff
- **Risk and urgency flags**
- **Follow-up recommendations**
- **n8n workflow example** for automation

## MVP use case

A guest submits an inquiry:
- Check-in / check-out dates
- Number of guests
- Budget
- Room preferences
- Special requests
- Contact details

The system:
1. normalizes the inquiry
2. extracts booking intent and booking quality
3. scores the lead
4. suggests next action
5. returns structured JSON that can feed a CRM, dashboard, or messaging workflow

## Tech stack

- **FastAPI** – backend API
- **Pydantic** – validation
- **OpenAI API** – structured AI analysis
- **n8n** – workflow orchestration
- **Pytest** – tests
- Optional later:
  - PostgreSQL
  - Redis
  - vector DB for FAQ/RAG
  - WhatsApp / email integrations

## Project structure

```bash
hospitality-sales-automation/
├── app/
│   ├── core/
│   │   └── config.py
│   ├── models/
│   │   └── schemas.py
│   ├── routers/
│   │   ├── health.py
│   │   └── inquiries.py
│   ├── services/
│   │   ├── lead_scoring.py
│   │   └── ai_analyzer.py
│   └── main.py
├── n8n/
│   └── sample_workflow.json
├── tests/
│   └── test_health.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Features

### 1. Inquiry intake
POST `/api/inquiries/analyze`

Accepts a hospitality lead and returns:
- normalized inquiry data
- lead score
- urgency level
- booking likelihood
- extracted guest needs
- follow-up suggestion
- AI-generated internal summary

### 2. Health endpoint
GET `/health`

### 3. Heuristic scoring
If AI is unavailable, the app still works with fallback business rules.

## Example request

```json
{
  "source": "website",
  "guest_name": "Anna Becker",
  "email": "anna@example.com",
  "phone": "+49 111 222 333",
  "check_in": "2026-06-14",
  "check_out": "2026-06-18",
  "guests": 2,
  "budget_total": 420,
  "property_type": "guesthouse",
  "message": "We need a quiet room with balcony if possible. Early check-in would be great."
}
```

## Example response

```json
{
  "lead_score": 78,
  "urgency": "medium",
  "booking_likelihood": "high",
  "recommended_action": "Send quote within 15 minutes and offer balcony upgrade if available.",
  "business_flags": ["early_check_in_request", "upgrade_opportunity"],
  "summary": "Couple planning a 4-night stay. Budget is realistic for a guesthouse booking. Good-fit lead with upsell potential.",
  "structured_insights": {
    "length_of_stay": 4,
    "estimated_budget_per_night": 105.0,
    "special_requests": ["quiet room", "balcony", "early check-in"]
  }
}
```

## Local setup

### 1. Clone repository
```bash
git clone https://github.com/yourname/hospitality-sales-automation.git
cd hospitality-sales-automation
```

### 2. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
```

Add your API key to `.env`:
```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4.1-mini
APP_ENV=development
```

### 5. Run server
```bash
uvicorn app.main:app --reload
```

Open docs:
- Swagger UI: `http://127.0.0.1:8000/docs`

## API endpoints

### `GET /health`
Returns service status.

### `POST /api/inquiries/analyze`
Analyzes hospitality inquiry.

## n8n automation flow idea

Included in `n8n/sample_workflow.json`.

Suggested real-world flow:
1. **Webhook** receives inquiry
2. **HTTP Request** sends data to FastAPI
3. **IF Node** checks lead score threshold
4. **Email / WhatsApp / CRM Node** sends staff alert
5. **Google Sheets / Airtable / CRM** logs result

## Production upgrade path

### Easy next steps
- save inquiries to PostgreSQL
- add availability lookup
- connect Gmail or WhatsApp
- auto-generate quote email draft
- add multilingual guest response templates
- dashboard for staff

### Advanced upgrades
- RAG for property FAQs and policies
- OTA integration layer
- room matching engine
- seasonal pricing engine
- abandoned inquiry follow-up automation
- sentiment analysis on guest messages

## Portfolio positioning

Use this project to pitch:
- hotel automation setup
- guesthouse inquiry workflow automation
- AI booking assistant MVP
- hospitality CRM enrichment
- AI-powered lead qualification system

Recommended Upwork positioning:
> I build AI-powered inquiry automation systems for hotels, guesthouses, and short-term rental operators. This includes lead capture APIs, AI qualification, quote workflows, and staff follow-up automation.

## Important note

This starter project is intentionally scoped as a **portfolio-grade MVP**. It is realistic, demoable, and extensible, but it does **not** include production integrations like PMS/Channel Manager/OTA connectivity out of the box.

## License

MIT


## Python 3.14 compatibility
This repo uses `pydantic>=2.12` because Pydantic 2.12 introduced initial Python 3.14 support.
