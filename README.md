# web_RPA_bot

> Playwright-powered RPA bot for automating repetitive web tasks — currently extends PythonAnywhere free-tier sites daily.

## ✨ Features
- 🤖 Headless browser automation via **Playwright**
- 🔐 Secrets management via `.secrets.json` (never committed)
- 🧩 Config-driven multi-site support (`src/config.py`)
- ⏱ Cron-ready with structured logging
- 🛡 Graceful per-target error isolation
- 🚀 One-liner setup: `python3 src/setup.py`

## 🚀 Quick Start

```bash
# 1. Clone & enter
git clone https://github.com/joelclouds/web_RPA_bot.git
cd web_RPA_bot

# 2. Run setup (venv + deps + browser + test)
python3 src/setup.py

# 3. Create secrets file
cp .secrets.json.example .secrets.json  # or create manually
chmod 600 .secrets.json

# 4. Run
source .venv/bin/activate && python main.py
```

## 🔐 Secrets (`/.secrets.json`)
```json
{
  "pythonanywhere_portofolio": {
    "login": {
      "username": "your_username",
      "password": "your_password"
    }
  }
}
```
⚠️ Add `.secrets.json` to `.gitignore`. Never commit credentials.

## ⚙️ Adding a New Target (`src/config.py`)
```python
"new_site": {
    "endpoints": {
        "login": {
            "url": "https://example.com/login",
            "values": {
                "username": SECRETS["new_site"]["login"]["username"],
                "password": SECRETS["new_site"]["login"]["password"],
            }
        },
        "target": {
            "form_url": "https://example.com/dashboard",
            "action_url": "https://example.com/extend"  # optional
        }
    }
}
```
Then implement the flow in `src/bot.py`.

## 📁 Project Structure
```
web_RPA_bot/
├── main.py              # Entry point
├── requirements.txt     # playwright==1.41.0
├── src/
│   ├── bot.py           # Bot logic (override run() per site)
│   ├── config.py        # Secrets loader + WEBSITES registry
│   └── setup.py         # One-time env setup + browser test
├── .secrets.json        # [IGNORED] Credentials
├── cronjob              # Cron snippet + MAILTO config
├── cron.log             # Runtime logs
└── README.md
```

## ⏰ Cron Deployment
```bash
# Edit crontab
crontab -e

# Add: daily 2 AM, log output, email errors
MAILTO="joelclouds@gmail.com"
0 2 * * * cd /path/to/web_RPA_bot && ./main.py >> cron.log 2>&1
```

## 🛠 Developing `src/bot.py`
```python
class Bot:
    def __init__(self, key: str, headless: bool = True):
        # loads config for `key` from WEBSITES
        ...
    
    def run(self):
        # 1. Launch browser
        # 2. Navigate to login.url, submit credentials
        # 3. Go to target.form_url / action_url
        # 4. Perform DOM actions (clicks, form fills, etc.)
        # 5. Close browser
        ...
```
💡 Tip: Use `headless=False` during development for visual debugging.

## 🧪 Testing
```bash
# Browser sanity check (included in setup.py)
python3 src/setup.py  # auto-runs test_browser()

# Manual test
source .venv/bin/activate
python -c "from src.bot import Bot; Bot('pythonanywhere_portofolio', headless=False).run()"
```

## ⚠️ Notes
- Respect target sites' ToS; automation may be restricted.
- Rotate credentials periodically; prefer OAuth/API keys where available.
- Logs are timestamped; monitor `cron.log` for failures.

---
*Built by Joel • Accra, GH • Portfolio project • Python • Playwright • RPA*
