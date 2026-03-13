# Google OAuth Setup — TalentQueue

This enables "Continue with Google" login on the login, signup, and join pages.
Takes ~10 minutes to set up.

---

## Step 1: Create a Google Cloud Project

1. Go to https://console.cloud.google.com/
2. Click **"Select a project"** → **"New Project"**
3. Name it `TalentQueue` → click **Create**

---

## Step 2: Enable Google OAuth API

1. In your project, go to **APIs & Services → Library**
2. Search for **"Google+ API"** → Enable it
3. Also enable **"Google Identity"** if you see it

---

## Step 3: Create OAuth 2.0 Credentials

1. Go to **APIs & Services → Credentials**
2. Click **"+ Create Credentials" → "OAuth 2.0 Client IDs"**
3. If prompted, configure the **OAuth consent screen** first:
   - User Type: **External**
   - App name: `TalentQueue`
   - Support email: your email
   - Scopes: add `email`, `profile`, `openid`
   - Test users: add your Gmail addresses
4. Back on credentials, choose **Application type: Web application**
5. Add **Authorized redirect URIs:**
   ```
   http://localhost:8000/auth/google/callback
   ```
   (For production, also add: `https://yourdomain.com/auth/google/callback`)
6. Click **Create**
7. You'll see your **Client ID** and **Client Secret** — copy both

---

## Step 4: Add to .env

Open (or create) your `.env` file in the `tq_final/` folder:

```env
GOOGLE_CLIENT_ID=123456789-abcdefgh.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=GOCSPX-your-secret-here
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback
```

---

## Step 5: Restart the server

```bash
python run.py
```

The "Continue with Google" buttons will now be active on the login page.

---

## How it works

| Scenario | What happens |
|---|---|
| **Company — new user** | Auto-creates account with Google name+email, redirects to dashboard |
| **Company — existing user** | Logs them in, redirects to dashboard |
| **Interviewer — existing user** | Logs them in (if approved), redirects to portal |
| **Interviewer — new user** | Redirects to `/join-as-interviewer` with email/name pre-filled |

---

## Troubleshooting

- **"redirect_uri_mismatch"** — The URI in Google Console must exactly match `GOOGLE_REDIRECT_URI` in your `.env`
- **Buttons greyed out** — `GOOGLE_CLIENT_ID` not set in `.env`
- **"App not verified"** — Ignore for dev; just click "Continue" on the warning screen
- **Works on localhost** — No HTTPS needed for local development

---

## Production checklist

- [ ] Add production domain to Authorized redirect URIs
- [ ] Set `GOOGLE_REDIRECT_URI=https://yourdomain.com/auth/google/callback` in production `.env`
- [ ] Complete Google OAuth consent screen verification (for public users)
