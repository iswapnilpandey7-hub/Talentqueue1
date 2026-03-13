# TalentQueue — Python Full Stack App

Interview-as-a-Service platform built with **FastAPI + Jinja2 + Supabase**.

## Quick Start (2 minutes)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start server (works without any API keys — uses in-memory mode)
python run.py
# OR
uvicorn app.main:app --reload --port 8000

# 3. Open browser
# → http://localhost:8000          (Homepage)
# → http://localhost:8000/dashboard (Company dashboard — pre-seeded demo data)
# → http://localhost:8000/docs      (Interactive API docs)
```

## What works without API keys (in-memory dev mode)
- ✅ All 13 public pages (Home, Why, Pricing, Demo, Join, Contact, etc.)
- ✅ Company dashboard with demo data (6 sample interviews + reports)
- ✅ Create new interview requests + matching algorithm
- ✅ View and submit scorecards → generates reports
- ✅ View reports with hire signal + score breakdown
- ✅ ROI calculator (live API)
- ✅ All form submissions (stored in memory)

## Add API keys for production features
Copy `.env.example` to `.env` and fill in:

| Key | What it enables |
|-----|----------------|
| `SUPABASE_URL` + `SUPABASE_SERVICE_ROLE_KEY` | Persistent database (replace in-memory) |
| `GOOGLE_CLIENT_ID/SECRET/REFRESH_TOKEN` | Auto-create Google Meet links |
| `RESEND_API_KEY` | Real email delivery |
| `MSG91_AUTH_KEY` | WhatsApp notifications |
| `ANTHROPIC_API_KEY` | AI candidate screening |
| `RAZORPAY_KEY_ID/SECRET` | Payment links in invoices |

## Project Structure
```
app/
  main.py          ← FastAPI app, startup, error handlers
  config.py        ← Settings from .env
  models.py        ← Pydantic request/response models
  algorithms.py    ← All 8 algorithms (matching, scheduling, scoring, etc.)
  database.py      ← Supabase client + in-memory fallback
  routers/
    public.py      ← Marketing pages (/, /why, /pricing, etc.)
    api.py         ← REST API (/api/...)
    dashboard.py   ← Company dashboard (/dashboard/...)
    interviewer.py ← Interviewer portal (/interviewer/...)
  templates/
    base.html      ← Apple-inspired design system
    pages/         ← All page templates
      dashboard/   ← Dashboard pages
      interviewer/ ← Interviewer portal pages
  static/          ← CSS, JS, images
scripts/
  schema.sql       ← Supabase database schema
run.py             ← Quick start script
```

## Key URLs
| URL | Description |
|-----|-------------|
| `/` | Homepage |
| `/dashboard` | Company dashboard (use `?company_id=demo-company-001`) |
| `/dashboard/interviews/new` | Submit new interview request |
| `/dashboard/reports` | View all reports |
| `/interviewer/interviews/{id}/scorecard` | Interviewer submits scorecard |
| `/api/health` | Health check |
| `/api/roi?engineers=10&hires=20` | ROI calculator |
| `/docs` | Interactive API documentation |

## Algorithms
1. **Interviewer Matching** — 5-factor weighted scoring (stack, specialization, rating, seniority, load)
2. **Google Meet Scheduling** — Google Calendar API, auto-creates Meet link, notifies both parties
3. **Scorecard Validation** — Word counts, generic phrase detection, evidence checks, score-feedback consistency
4. **Report Generation** — Compute hire signal, build structured report, quality flags
5. **Pipeline State Machine** — 13 states, valid transitions, SLA timers
6. **Interviewer Quality** — Reputation score, bias detection (leniency, severity, central tendency, halo)
7. **Billing & Usage** — Plan limits, overage calculation, GST-inclusive invoice generation
8. **AI Screening** — Claude API for written answer evaluation, resume signal extraction
9. **Notifications** — Email (Resend) + WhatsApp (MSG91) with templates

## Google Meet Setup (optional)
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Enable Google Calendar API
3. Create OAuth2 credentials
4. Get a refresh token using the OAuth2 playground
5. Add to `.env`

The app works without this — you can paste your own Meet/Zoom/Teams link when scheduling.
