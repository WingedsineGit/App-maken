"""
Scheduler module voor dagelijkse nieuwsupdates
"""

import schedule
import time
from datetime import datetime
from news_fetcher import NewsFetcher
from database import NewsDatabase
import config


class NewsScheduler:
    def __init__(self):
        self.fetcher = NewsFetcher()
        self.db = NewsDatabase()

    def fetch_news_job(self):
        """Job die dagelijks wordt uitgevoerd"""
        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Dagelijkse nieuwsupdate gestart...")

        # Haal nieuws op
        self.fetcher.fetch_all_sources()

        # Verwijder oude artikelen
        deleted = self.db.clean_old_articles()
        if deleted > 0:
            print(f"  {deleted} oude artikelen verwijderd")

        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Dagelijkse nieuwsupdate voltooid!\n")

    def run_once(self):
        """Voer de job één keer uit (voor testen)"""
        self.fetch_news_job()

    def start(self):
        """Start de scheduler"""
        print(f"Scheduler gestart. Nieuws wordt dagelijks opgehaald om {config.FETCH_TIME}")
        print("Druk op Ctrl+C om te stoppen\n")

        # Voer direct één keer uit bij opstarten
        self.fetch_news_job()

        # Plan dagelijkse updates
        schedule.every().day.at(config.FETCH_TIME).do(self.fetch_news_job)

        # Blijf draaien
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check elke minuut
        except KeyboardInterrupt:
            print("\nScheduler gestopt")
