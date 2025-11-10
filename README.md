# Nederlandse Nieuws App

Een Python applicatie die automatisch nieuws verzamelt van verschillende Nederlandse nieuwswebsites en deze dagelijks aan je presenteert via een mooie command-line interface.

## Functies

- **Automatisch nieuws ophalen** van populaire Nederlandse nieuwsbronnen
- **Dagelijkse updates** via een ingebouwde scheduler
- **Mooie CLI interface** met kleurrijke weergave
- **Lokale database** voor het bijhouden van artikelen
- **Meerdere nieuwsbronnen**:
  - NOS Nieuws
  - NU.nl
  - Tweakers (tech nieuws)
  - Algemeen Dagblad
  - De Volkskrant

## Installatie

### Vereisten

- Python 3.7 of hoger
- pip (Python package manager)

### Stappen

1. Clone of download deze repository

2. Installeer de benodigde packages:
```bash
pip install -r requirements.txt
```

## Gebruik

### Snelle Start (Demo Modus)

Voor een snelle demo van de applicatie, kun je de demo modus gebruiken:

1. Open `config.py`
2. Zet `USE_DEMO_DATA = True`
3. Run de app: `python main.py`

De demo modus gebruikt voorbeeldartikelen om de functionaliteit te demonstreren zonder echte RSS feeds op te halen.

### De applicatie starten

```bash
python main.py
```

Of met demo data:
```bash
python quick_test.py
```

### Menu opties

Wanneer je de applicatie start, krijg je een menu met de volgende opties:

1. **Bekijk recent nieuws** - Toon nieuws van de laatste 24 uur
2. **Bekijk nieuws per bron** - Filter nieuws op specifieke nieuwsbron
3. **Haal nu nieuws op** - Direct nieuwe artikelen ophalen
4. **Start dagelijkse scheduler** - Automatisch dagelijks nieuws ophalen
5. **Bekijk statistieken** - Statistieken over opgehaalde artikelen
6. **Afsluiten** - Sluit de applicatie af

### Scheduler gebruiken

De scheduler haalt automatisch dagelijks nieuws op. Standaard gebeurt dit om 8:00 uur.

Om de scheduler te starten:
1. Start de applicatie met `python main.py`
2. Kies optie 4: "Start dagelijkse scheduler"
3. Bevestig met "ja"
4. De applicatie blijft draaien en haalt dagelijks nieuws op

### Als achtergrondproces draaien

Je kunt de scheduler ook als achtergrondproces draaien:

```bash
# Linux/Mac
nohup python scheduler.py &

# Of met screen
screen -S nieuws
python scheduler.py
# Druk Ctrl+A, dan D om te detachen
```

## Configuratie

Je kunt de instellingen aanpassen in `config.py`:

- `FETCH_TIME`: Tijdstip voor dagelijkse update (standaard: "08:00")
- `MAX_ARTICLES_PER_SOURCE`: Aantal artikelen per bron (standaard: 10)
- `DAYS_TO_KEEP_ARTICLES`: Aantal dagen om artikelen te bewaren (standaard: 7)
- `USE_DEMO_DATA`: Gebruik demo data in plaats van echte RSS feeds (standaard: False)

### Demo Modus vs Echte RSS Feeds

**Demo Modus** (`USE_DEMO_DATA = True`):
- Gebruikt voorbeeldartikelen voor testing
- Geen internetverbinding nodig
- Ideaal voor ontwikkeling en demonstratie

**Echte RSS Feeds** (`USE_DEMO_DATA = False`):
- Haalt actueel nieuws op van RSS feeds
- Vereist internetverbinding
- Sommige websites kunnen bot-detectie hebben (403 errors)
- De app heeft een automatische fallback naar demo data bij problemen

### Nieuwsbronnen toevoegen

Je kunt eenvoudig extra RSS feeds toevoegen in `config.py`:

```python
DUTCH_NEWS_SOURCES = {
    'NieuweBron': {
        'name': 'Naam van de Bron',
        'url': 'https://example.com/rss',
        'description': 'Beschrijving van de bron'
    }
}
```

## Project structuur

```
.
├── main.py              # CLI interface en applicatie entry point
├── config.py            # Configuratie (nieuwsbronnen, instellingen)
├── database.py          # Database functionaliteit (SQLite)
├── news_fetcher.py      # RSS feed ophalen
├── scheduler.py         # Dagelijkse scheduler
├── requirements.txt     # Python dependencies
└── README.md           # Deze file
```

## Database

De applicatie gebruikt SQLite voor lokale opslag. De database `dutch_news.db` wordt automatisch aangemaakt bij het eerste gebruik.

### Database schema

- **articles**: Opslag van nieuwsartikelen
  - id, source, title, link, description
  - published_date, fetched_date, read

## Troubleshooting

### Probleem: Module niet gevonden

**Oplossing**: Installeer de requirements opnieuw:
```bash
pip install -r requirements.txt
```

### Probleem: RSS feed kan niet worden opgehaald (403 Forbidden errors)

**Oplossing**:
- Sommige Nederlandse nieuwssites hebben bot-bescherming
- De app gebruikt automatisch demo data als fallback
- Of zet `USE_DEMO_DATA = True` in `config.py` voor de demo modus
- Je kunt alternatieve RSS feeds toevoegen die wel werken (zie sectie "Nieuwsbronnen toevoegen")

**Aanbevolen RSS feeds die meestal werken:**
- Lokale blogs en persoonlijke websites
- Open nieuws platforms
- Je eigen RSS feeds

**Let op:** Sommige grote Nederlandse nieuwssites blokkeren geautomatiseerde requests. Dit is normaal en de app heeft hier rekening mee gehouden met de demo modus en fallback functionaliteit.

### Probleem: Database errors

**Oplossing**: Verwijder `dutch_news.db` en start de app opnieuw. De database wordt automatisch opnieuw aangemaakt.

## Technische details

- **Taal**: Python 3
- **Database**: SQLite3
- **RSS Parser**: feedparser
- **Scheduler**: schedule
- **CLI UI**: rich
- **HTTP Requests**: requests

## Licentie

Dit project is vrij te gebruiken voor persoonlijke doeleinden.

## Bijdragen

Suggesties en verbeteringen zijn welkom! Open een issue of pull request.

## Toekomstige features

Mogelijke uitbreidingen voor de toekomst:
- [ ] Web interface met Flask/FastAPI
- [ ] Email notificaties voor belangrijk nieuws
- [ ] Zoekfunctionaliteit in artikelen
- [ ] Categorie filtering (sport, economie, etc.)
- [ ] Export naar PDF of email
- [ ] RSS feed aggregatie voor persoonlijke feeds
- [ ] Sentiment analyse van nieuws
- [ ] Push notificaties via mobile app

## Contact

Voor vragen of feedback, open een issue in de repository.

---

**Gemaakt met ❤️ voor Nederlandse nieuwslezers**
