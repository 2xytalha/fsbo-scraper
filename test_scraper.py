import sys
import logging
from scraper.engine import ScraperEngine

logging.basicConfig(level=logging.INFO)
def log(msg): print(msg)
engine = ScraperEngine(log, log)
try:
    data = engine.start("https://www.sahibinden.com/satilik-daire/istanbul-kucukcekmece-halkali-halkali-merkez-mh", max_pages=1, headless=True)
    print("\n--- RESULTS ---")
    for d in data[:3]:
        print(f"Title: {d['title']}")
        print(f"URL: {d['detail_url']}")
except Exception as e:
    print(e)
finally:
    engine._cleanup()
