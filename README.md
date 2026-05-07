# AI Subscription & Membership Tracker

AI-powered web app that analyzes bank or credit card statements to detect recurring subscriptions and memberships.

Built with:
- Python
- Streamlit
- PDFPlumber
- Regex-based AI-style transaction detection

---

# Features

- Upload multiple PDF bank statements
- Detect recurring subscriptions automatically
- Extract:
  - Merchant name
  - Monthly charge
  - Last renewal date
- Modern dashboard UI
- Total estimated monthly subscription spend
- Responsive subscription cards
- Supports multiple months of statements

---

# Supported Services

The app currently detects:

- Netflix
- Spotify
- Apple
- Amazon Prime
- Uber One
- Doordash
- ChatGPT/OpenAI
- Hulu
- Disney+
- YouTube Premium

You can easily add more services inside `subscription_keywords`.

---

# Project Structure

```bash
ai-subscription-tracker/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── sample-statements/

1. Clone Repository
git clone https://github.com/yourusername/ai-subscription-tracker.git

cd ai-subscription-tracker

2. Create Virtual Environment
Mac/Linux
python3 -m venv venv

source venv/bin/activate
Windows
python -m venv venv

venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt
Run Application
streamlit run app.py

How It Works
Upload 3–6 months of PDF statements
App extracts text from PDFs
Detects recurring merchants
Extracts:
Payment amount
Renewal date
Displays subscription dashboard

Future Improvements
AI-based recurring payment prediction
CSV/Excel export
OCR support for scanned statements
Category analytics
Email reminders for renewals
Subscription cancellation suggestions

Tech Stack
Python
Streamlit
PDFPlumber
HTML/CSS
Regex Parsing