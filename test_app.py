#!/usr/bin/env python3
"""
Test script voor de Nederlandse Nieuws App
"""

from news_fetcher import NewsFetcher
from database import NewsDatabase

def test_fetch():
    print("Testing nieuws fetch functionaliteit...\n")

    fetcher = NewsFetcher()

    # Test één bron
    print("Test 1: Fetch NOS nieuws")
    print("-" * 40)
    results = fetcher.fetch_source('NOS')
    print(f"Resultaat: {results} nieuwe artikelen\n")

    # Test alle bronnen
    print("Test 2: Fetch alle bronnen")
    print("-" * 40)
    results = fetcher.fetch_all_sources()
    print(f"\nResultaten: {results}\n")

    # Test database
    print("Test 3: Database test")
    print("-" * 40)
    db = NewsDatabase()
    articles = db.get_recent_articles(days=1)
    print(f"Totaal artikelen in database: {len(articles)}")

    if articles:
        print("\nVoorbeeld artikel:")
        article = articles[0]
        print(f"  Bron: {article['source']}")
        print(f"  Titel: {article['title']}")
        print(f"  Link: {article['link'][:60]}...")

    # Statistieken
    print("\nTest 4: Statistieken")
    print("-" * 40)
    stats = db.get_statistics()
    print(f"Totaal artikelen: {stats['total_articles']}")
    print(f"Ongelezen: {stats['unread_articles']}")
    print(f"Artikelen per bron: {stats['articles_per_source']}")

    print("\n" + "=" * 40)
    print("Tests compleet!")
    print("=" * 40)

if __name__ == "__main__":
    test_fetch()
