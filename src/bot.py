import logging, time, random
from playwright.sync_api import sync_playwright, TimeoutError
from src.config import WEBSITES

logger = logging.getLogger(__name__)

# Stealth: Mask automation flags
STEALTH_SCRIPT = """
    Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
    Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3, 4, 5] });
    Object.defineProperty(navigator, 'languages', { get: () => ['en-US', 'en'] });
    window.chrome = { runtime: {} };
"""

class Bot:
    def __init__(self, website_key: str, headless: bool = True):
        if website_key not in WEBSITES:
            raise ValueError(f"Unknown website key: {website_key}")

        self.config = WEBSITES[website_key]["endpoints"]
        self.login = self.config.get("login", {})
        self.target = self.config.get("target", {})
        self.headless = headless  # Must be boolean

    def _human_delay(self, min_s=1, max_s=3):
        time.sleep(random.uniform(min_s, max_s))

    def run(self) -> int:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                headless=self.headless,  # Fixed: boolean only
                args=[
                    '--disable-blink-features=AutomationControlled',
                    '--disable-dev-shm-usage',
                    '--no-sandbox',
                    '--disable-web-security',
                    '--disable-features=IsolateOrigins,site-per-process'
                ]
            )
            context = browser.new_context(
                viewport={"width": 1920, "height": 1080},
                # Let Playwright set default UA to match browser version exactly
                user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
            context.add_init_script(STEALTH_SCRIPT)
            page = context.new_page()

            try:
                # 1. Login
                if self.login.get("values"):
                    logger.info("Navigating to login...")
                    page.goto(self.login["url"], wait_until="networkidle")
                    self._human_delay(2, 4)

                    page.fill('input[name="auth-username"]', self.login["values"]["username"])
                    self._human_delay(0.5, 1)
                    page.fill('input[name="auth-password"]', self.login["values"]["password"])
                    self._human_delay(1, 2)

                    logger.info("Clicking login...")
                    with page.expect_navigation(wait_until="networkidle"):
                        page.click('button[type="submit"]')

                    if "login" in page.url.lower():
                        raise RuntimeError("Login failed")
                    logger.info("Login OK")

                # 2. Navigate
                form_url = self.target['form_url']
                logger.info(f"Navigating to {form_url}...")
                page.goto(form_url, wait_until="networkidle")
                self._human_delay(3, 5)

                # 3. Click Extend
                logger.info("Finding extend button...")
                btn = page.locator('button.webapp_extend, input.webapp_extend, button:has-text("Run until")').first

                if not btn.is_visible():
                    page.screenshot(path="/tmp/error_stealth.png")
                    raise RuntimeError("Button not found")

                logger.info("Clicking extend...")
                with page.expect_response(lambda r: "extend" in r.url.lower(), timeout=5000):
                    btn.click()

                self._human_delay(2, 4)
                logger.info("✓ Success")
                return 0

            except Exception as e:
                page.screenshot(path="/tmp/error_stealth.png")
                logger.error(f"Failed: {e}")
                raise
            finally:
                browser.close()
