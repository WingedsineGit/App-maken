"""
News fetcher module voor het ophalen van RSS feeds
"""

import requests
import xml.etree.ElementTree as ET
from datetime import datetime
from typing import List, Dict
from dateutil import parser as date_parser
import config
from database import NewsDatabase

# Import demo data (optioneel)
try:
    from demo_data import get_demo_articles
    DEMO_AVAILABLE = True
except ImportError:
    DEMO_AVAILABLE = False


class NewsFetcher:
    def __init__(self):
        self.db = NewsDatabase()
        self.sources = config.DUTCH_NEWS_SOURCES

    def fetch_feed(self, source_name: str, feed_url: str) -> List[Dict]:
        """Haal RSS feed op van een nieuwsbron"""
        # Als demo modus aan staat, gebruik demo data
        if config.USE_DEMO_DATA and DEMO_AVAILABLE:
            print(f"Fetching nieuws van {source_name}... (demo modus)")
            return get_demo_articles(source=source_name, count=config.MAX_ARTICLES_PER_SOURCE)

        try:
            print(f"Fetching nieuws van {source_name}...")

            # Haal RSS feed op
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'application/rss+xml, application/xml, text/xml, */*',
                'Accept-Language': 'nl-NL,nl;q=0.9,en;q=0.8',
            }
            response = requests.get(feed_url, headers=headers, timeout=15, allow_redirects=True)
            response.raise_for_status()

            # Parse XML
            root = ET.fromstring(response.content)

            articles = []
            items = root.findall('.//item')[:config.MAX_ARTICLES_PER_SOURCE]

            for item in items:
                title_elem = item.find('title')
                link_elem = item.find('link')
                desc_elem = item.find('description')
                pubdate_elem = item.find('pubDate')

                article = {
                    'source': source_name,
                    'title': title_elem.text if title_elem is not None else 'Geen titel',
                    'link': link_elem.text if link_elem is not None else '',
                    'description': self._clean_html(desc_elem.text if desc_elem is not None else ''),
                    'published_date': self._parse_date(pubdate_elem.text if pubdate_elem is not None else None)
                }
                articles.append(article)

            return articles

        except Exception as e:
            print(f"Fout bij ophalen feed van {source_name}: {e}")
            # Fallback naar demo data als beschikbaar
            if DEMO_AVAILABLE:
                print(f"  -> Gebruik demo data als fallback")
                return get_demo_articles(source=source_name, count=config.MAX_ARTICLES_PER_SOURCE)
            return []

    def _clean_html(self, text: str) -> str:
        """Verwijder HTML tags uit tekst"""
        if not text:
            return ''
        # Simpele HTML tag verwijdering
        import re
        clean = re.sub(r'<[^>]+>', '', text)
        return clean.strip()

    def _parse_date(self, date_str: str) -> str:
        """Parse de publicatiedatum van een artikel"""
        if not date_str:
            return datetime.now().isoformat()

        try:
            dt = date_parser.parse(date_str)
            return dt.isoformat()
        except:
            return datetime.now().isoformat()

    def fetch_all_sources(self) -> Dict[str, int]:
        """Haal nieuws op van alle bronnen"""
        print("\n" + "="*60)
        print("Start met ophalen van Nederlands nieuws...")
        print("="*60 + "\n")

        results = {}

        for source_id, source_info in self.sources.items():
            articles = self.fetch_feed(source_info['name'], source_info['url'])

            new_count = 0
            for article in articles:
                if self.db.add_article(
                    article['source'],
                    article['title'],
                    article['link'],
                    article['description'],
                    article['published_date']
                ):
                    new_count += 1

            results[source_info['name']] = new_count
            print(f"  {source_info['name']}: {new_count} nieuwe artikelen")

        print("\n" + "="*60)
        print(f"Totaal: {sum(results.values())} nieuwe artikelen opgehaald")
        print("="*60 + "\n")

        return results

    def fetch_source(self, source_name: str) -> int:
        """Haal nieuws op van een specifieke bron"""
        for source_id, source_info in self.sources.items():
            if source_info['name'].lower() == source_name.lower() or source_id.lower() == source_name.lower():
                articles = self.fetch_feed(source_info['name'], source_info['url'])

                new_count = 0
                for article in articles:
                    if self.db.add_article(
                        article['source'],
                        article['title'],
                        article['link'],
                        article['description'],
                        article['published_date']
                    ):
                        new_count += 1

                print(f"{source_info['name']}: {new_count} nieuwe artikelen opgehaald")
                return new_count

        print(f"Bron '{source_name}' niet gevonden")
        return 0
