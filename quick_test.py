#!/usr/bin/env python3
"""Quick test met demo data"""
import config
config.USE_DEMO_DATA = True

from news_fetcher import NewsFetcher
from database import NewsDatabase

print("Quick test met demo data...\n")

db = NewsDatabase()
fetcher = NewsFetcher()

# Test fetch
results = fetcher.fetch_all_sources()
print(f"\nResultaten: {results}")

# Check database
articles = db.get_recent_articles(days=1)
print(f"\nArtikelen in database: {len(articles)}")

if articles:
    print("\nVoorbeeld artikelen:")
    for i, art in enumerate(articles[:3], 1):
        print(f"{i}. [{art['source']}] {art['title']}")

print("\n✓ Test geslaagd!")
