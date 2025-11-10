"""
Configuratie voor Nederlandse nieuwsbronnen
"""

DUTCH_NEWS_SOURCES = {
    'NOS': {
        'name': 'NOS Nieuws',
        'url': 'https://feeds.nos.nl/nosnieuwsalgemeen',
        'description': 'Algemeen nieuws van NOS'
    },
    'NU.nl': {
        'name': 'NU.nl Algemeen',
        'url': 'https://www.nu.nl/rss/Algemeen',
        'description': 'Algemeen nieuws van NU.nl'
    },
    'NOS_Sport': {
        'name': 'NOS Sport',
        'url': 'https://feeds.nos.nl/nossportalgemeen',
        'description': 'Sport nieuws van NOS'
    },
    'NU_Tech': {
        'name': 'NU.nl Tech',
        'url': 'https://www.nu.nl/rss/Tech',
        'description': 'Tech nieuws van NU.nl'
    },
    'RTL_Nieuws': {
        'name': 'RTL Nieuws',
        'url': 'https://www.rtlnieuws.nl/rss',
        'description': 'RTL Nieuws algemeen'
    }
}

# Database configuratie
DATABASE_NAME = 'dutch_news.db'

# Scheduler configuratie
FETCH_TIME = "08:00"  # Dagelijks om 8:00 uur
MAX_ARTICLES_PER_SOURCE = 10
DAYS_TO_KEEP_ARTICLES = 7

# Demo modus - Gebruik demo data als RSS feeds niet werken
# Dit is handig voor development en testing
USE_DEMO_DATA = False  # Zet op True om demo data te gebruiken
