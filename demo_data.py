"""
Demo data voor ontwikkeling en testing
"""

from datetime import datetime, timedelta
import random

DEMO_ARTICLES = [
    {
        'source': 'NOS Nieuws',
        'title': 'Kabinet presenteert begroting voor volgend jaar',
        'link': 'https://nos.nl/artikel/demo1',
        'description': 'Het kabinet heeft vandaag de begroting voor het komende jaar gepresenteerd. Er worden flinke investeringen gedaan in onderwijs en zorg.',
        'published_date': (datetime.now() - timedelta(hours=2)).isoformat()
    },
    {
        'source': 'NOS Nieuws',
        'title': 'Recordaantal bezoekers in Nederlandse musea',
        'link': 'https://nos.nl/artikel/demo2',
        'description': 'Nederlandse musea hebben dit jaar een recordaantal bezoekers ontvangen. Het Rijksmuseum spant de kroon.',
        'published_date': (datetime.now() - timedelta(hours=5)).isoformat()
    },
    {
        'source': 'NU.nl Algemeen',
        'title': 'Weer verwachting: Zonnig weekend in aantocht',
        'link': 'https://nu.nl/artikel/demo3',
        'description': 'Het KNMI voorspelt een zonnig weekend met temperaturen tot 20 graden. Perfect weer voor buitenactiviteiten.',
        'published_date': (datetime.now() - timedelta(hours=3)).isoformat()
    },
    {
        'source': 'NU.nl Algemeen',
        'title': 'Nieuwe studie toont effectiviteit van thuiswerken',
        'link': 'https://nu.nl/artikel/demo4',
        'description': 'Onderzoek wijst uit dat thuiswerken de productiviteit kan verhogen, mits goed georganiseerd.',
        'published_date': (datetime.now() - timedelta(hours=7)).isoformat()
    },
    {
        'source': 'NU.nl Tech',
        'title': 'Nederlandse startup ontwikkelt innovatieve batterij',
        'link': 'https://nu.nl/tech/demo5',
        'description': 'Een Nederlands bedrijf heeft een nieuwe batterijt technologie ontwikkeld die elektrische auto\'s langer mee laat gaan.',
        'published_date': (datetime.now() - timedelta(hours=4)).isoformat()
    },
    {
        'source': 'NOS Sport',
        'title': 'Oranje wint oefeninterland met ruime cijfers',
        'link': 'https://nos.nl/sport/demo6',
        'description': 'Het Nederlands elftal heeft de oefeninterland gewonnen met 3-0. De ploeg toonde zich in goede vorm.',
        'published_date': (datetime.now() - timedelta(hours=8)).isoformat()
    },
    {
        'source': 'RTL Nieuws',
        'title': 'Verkeer loopt vast door wegwerkzaamheden',
        'link': 'https://rtlnieuws.nl/demo7',
        'description': 'Op verschillende plekken in het land staat het verkeer vast door werkzaamheden aan snelwegen.',
        'published_date': (datetime.now() - timedelta(hours=1)).isoformat()
    },
    {
        'source': 'RTL Nieuws',
        'title': 'Woningmarkt laat lichte versoepeling zien',
        'link': 'https://rtlnieuws.nl/demo8',
        'description': 'De woningmarkt lijkt iets te versoepelen, met meer aanbod en langere verkooptijden.',
        'published_date': (datetime.now() - timedelta(hours=6)).isoformat()
    },
]

def get_demo_articles(source=None, count=10):
    """Haal demo artikelen op"""
    if source:
        articles = [a for a in DEMO_ARTICLES if a['source'] == source]
    else:
        articles = DEMO_ARTICLES.copy()

    # Shuffle voor variatie
    random.shuffle(articles)
    return articles[:count]
