# 🏨 AI Hospitality Sales Automation

AI-powered backend system for hotels, guesthouses, and Airbnb hosts to automate booking inquiries and guest communication.

---

## 🚀 What This Project Does

This system helps hospitality businesses:

* Analyze incoming booking inquiries
* Score and prioritize leads
* Extract key details from guest messages
* Automatically generate professional replies using AI

---

## 💡 Key Features

### 🔍 Inquiry Analysis

* Detect booking intent and urgency
* Estimate booking likelihood
* Extract structured data (dates, guests, requests)

### 📊 Lead Scoring

* Score each inquiry (0–100)
* Identify high-value guests
* Recommend next actions

### 🤖 AI Auto-Reply Generator

* Generate professional email replies
* Support WhatsApp-style messages
* Customize tone (professional, warm, concise)

---

## 🛠 Tech Stack

* FastAPI (Python backend)
* OpenAI API (AI responses)
* Pydantic (data validation)
* n8n (automation-ready workflows)

---

## ⚡ Example Workflow

1. Guest sends inquiry
2. System analyzes request
3. Lead is scored
4. AI generates reply
5. Business responds instantly

---

## 📡 API Endpoints

### Analyze Inquiry

POST `/api/inquiries/analyze`

### Generate Reply

POST `/api/inquiries/reply`

---

## ▶️ Run Locally

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:
http://127.0.0.1:8000/docs

---

## 💼 Use Cases

* Hotels & guesthouses
* Airbnb hosts
* Property managers
* Booking agencies

---

## 📈 Business Value

* Faster response time
* Higher booking conversion
* Less manual work
* Better guest experience

---

## 🔗 Future Improvements

* Price estimation engine
* Multi-language replies
* WhatsApp / Telegram integration
* CRM integration

---

## 👤 Author

Built by Irakli
