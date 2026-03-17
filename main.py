#!.venv/bin/python3
import logging
from src.bot import Bot
from src.config import WEBSITES

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)

def main():
    total = len( WEBSITES.keys() )
    count = 0
    for key in WEBSITES.keys():
        count += 1
        logging.info(f"▶ {key}\t\t{count}/{total}")
        try:
            bot = Bot(key, headless=True)
            bot.run()
            logging.info(f"✓ Complete: {key}")
        except Exception as e:
            logging.error(f"✗ Failed: {key} — {e}")

if __name__ == "__main__":
    main()
