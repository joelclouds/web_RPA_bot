import json, logging
from pathlib import Path

SECRETS_FILEPATH = Path(__file__).parent.parent / ".secrets.json"
if not SECRETS_FILEPATH.is_file():
    raise RuntimeError(f"Secrets file '{SECRETS_FILEPATH}' not found")

try:
    with open(SECRETS_FILEPATH, "r") as f:
        SECRETS = json.load(f)
except Exception as e:
    logging.error(f"Failed to load secrets: {e}", exc_info=True)
    raise

if not SECRETS:
    raise ValueError(f"Secrets file '{SECRETS_FILEPATH}' is empty")

WEBSITES = {
    # Full config: login + form_url + action_url
    "pythonanywhere_portofolio": {
        "endpoints": {
            "login": {
                "url": "https://www.pythonanywhere.com/login/",
                "values": {
                    "username": SECRETS["pythonanywhere_portofolio"]["login"]["username"],
                    "password": SECRETS["pythonanywhere_portofolio"]["login"]["password"],
                }
            },
            "target": {
                "form_url": "https://www.pythonanywhere.com/user/joelclouds/webapps/",
            }
        }
    },
}
