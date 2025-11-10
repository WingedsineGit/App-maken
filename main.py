#!/usr/bin/env python3
"""
Nederlandse Nieuws App - CLI Interface
Een app die nieuws van verschillende Nederlandse nieuwswebsites verzamelt
"""

import sys
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich.markdown import Markdown
from rich import box

from database import NewsDatabase
from news_fetcher import NewsFetcher
from scheduler import NewsScheduler
import config


console = Console()


class NewsApp:
    def __init__(self):
        self.db = NewsDatabase()
        self.fetcher = NewsFetcher()
        self.scheduler = NewsScheduler()

    def show_main_menu(self):
        """Toon het hoofdmenu"""
        console.clear()
        console.print(Panel.fit(
            "[bold cyan]📰 Nederlandse Nieuws App[/bold cyan]\n"
            "Blijf op de hoogte van het laatste Nederlandse nieuws",
            border_style="cyan"
        ))
        console.print()

        menu_items = [
            "1. Bekijk recent nieuws",
            "2. Bekijk nieuws per bron",
            "3. Haal nu nieuws op",
            "4. Start dagelijkse scheduler",
            "5. Bekijk statistieken",
            "6. Afsluiten"
        ]

        for item in menu_items:
            console.print(f"  {item}")
        console.print()

    def display_articles(self, articles, title="Recent Nieuws"):
        """Toon artikelen in een mooie tabel"""
        if not articles:
            console.print("[yellow]Geen artikelen gevonden[/yellow]")
            return

        table = Table(title=title, box=box.ROUNDED, show_lines=True)
        table.add_column("#", style="cyan", width=4)
        table.add_column("Bron", style="magenta", width=15)
        table.add_column("Titel", style="white", width=60)
        table.add_column("Datum", style="green", width=19)

        for idx, article in enumerate(articles, 1):
            read_marker = "✓" if article['read'] else "•"
            date_str = article['fetched_date'][:19].replace('T', ' ')

            table.add_row(
                f"{read_marker} {idx}",
                article['source'],
                article['title'][:60],
                date_str
            )

        console.print(table)
        console.print(f"\n[dim]Totaal: {len(articles)} artikelen[/dim]")

    def view_article_details(self, article):
        """Toon details van een artikel"""
        console.clear()

        content = f"""
# {article['title']}

**Bron:** {article['source']}
**Link:** {article['link']}
**Datum:** {article['published_date'][:19].replace('T', ' ')}

---

{article['description']}
        """

        console.print(Panel(Markdown(content), border_style="cyan"))

        # Markeer als gelezen
        self.db.mark_as_read(article['id'])

    def view_recent_news(self):
        """Bekijk recent nieuws"""
        console.clear()
        console.print("[bold cyan]Recent Nieuws (laatste 24 uur)[/bold cyan]\n")

        articles = self.db.get_recent_articles(days=1)
        self.display_articles(articles, "Nieuws van vandaag")

        if articles:
            console.print("\n[dim]Kies een artikel om te lezen (nummer), of druk op Enter om terug te gaan[/dim]")
            choice = Prompt.ask("", default="")

            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(articles):
                    self.view_article_details(articles[idx])
                    Prompt.ask("\nDruk op Enter om terug te gaan")

    def view_news_by_source(self):
        """Bekijk nieuws per bron"""
        console.clear()
        console.print("[bold cyan]Beschikbare nieuwsbronnen:[/bold cyan]\n")

        sources = list(config.DUTCH_NEWS_SOURCES.keys())
        for idx, source in enumerate(sources, 1):
            info = config.DUTCH_NEWS_SOURCES[source]
            console.print(f"  {idx}. {info['name']} - {info['description']}")

        console.print()
        choice = IntPrompt.ask("Kies een bron (nummer)", default=0)

        if 1 <= choice <= len(sources):
            source_id = sources[choice - 1]
            source_name = config.DUTCH_NEWS_SOURCES[source_id]['name']

            console.clear()
            console.print(f"[bold cyan]Nieuws van {source_name}[/bold cyan]\n")

            articles = self.db.get_recent_articles(days=7, source=source_name)
            self.display_articles(articles, f"Nieuws van {source_name}")

            if articles:
                console.print("\n[dim]Kies een artikel om te lezen (nummer), of druk op Enter om terug te gaan[/dim]")
                article_choice = Prompt.ask("", default="")

                if article_choice.isdigit():
                    idx = int(article_choice) - 1
                    if 0 <= idx < len(articles):
                        self.view_article_details(articles[idx])
                        Prompt.ask("\nDruk op Enter om terug te gaan")

    def fetch_news_now(self):
        """Haal nu nieuws op"""
        console.clear()
        console.print("[bold cyan]Nieuws ophalen...[/bold cyan]\n")

        self.fetcher.fetch_all_sources()

        console.print("\n[green]✓ Nieuws succesvol opgehaald![/green]")
        Prompt.ask("\nDruk op Enter om terug te gaan")

    def start_scheduler(self):
        """Start de dagelijkse scheduler"""
        console.clear()
        console.print("[bold cyan]Dagelijkse Scheduler[/bold cyan]\n")
        console.print(f"De scheduler haalt dagelijks om {config.FETCH_TIME} nieuws op.")
        console.print("De app blijft draaien en haalt automatisch nieuws op.\n")

        confirm = Prompt.ask("Wil je de scheduler starten?", choices=["ja", "nee"], default="nee")

        if confirm == "ja":
            self.scheduler.start()

    def show_statistics(self):
        """Toon statistieken"""
        console.clear()
        console.print("[bold cyan]Statistieken[/bold cyan]\n")

        stats = self.db.get_statistics()

        table = Table(box=box.ROUNDED)
        table.add_column("Statistiek", style="cyan")
        table.add_column("Waarde", style="green", justify="right")

        table.add_row("Totaal artikelen", str(stats['total_articles']))
        table.add_row("Gelezen artikelen", str(stats['read_articles']))
        table.add_row("Ongelezen artikelen", str(stats['unread_articles']))

        console.print(table)
        console.print("\n[bold cyan]Artikelen per bron:[/bold cyan]\n")

        source_table = Table(box=box.ROUNDED)
        source_table.add_column("Bron", style="magenta")
        source_table.add_column("Aantal", style="green", justify="right")

        for source, count in stats['articles_per_source'].items():
            source_table.add_row(source, str(count))

        console.print(source_table)
        Prompt.ask("\nDruk op Enter om terug te gaan")

    def run(self):
        """Start de applicatie"""
        while True:
            self.show_main_menu()
            choice = Prompt.ask("Kies een optie", choices=["1", "2", "3", "4", "5", "6"])

            if choice == "1":
                self.view_recent_news()
            elif choice == "2":
                self.view_news_by_source()
            elif choice == "3":
                self.fetch_news_now()
            elif choice == "4":
                self.start_scheduler()
            elif choice == "5":
                self.show_statistics()
            elif choice == "6":
                console.print("\n[cyan]Tot ziens! 👋[/cyan]\n")
                sys.exit(0)


def main():
    """Hoofdfunctie"""
    try:
        app = NewsApp()
        app.run()
    except KeyboardInterrupt:
        console.print("\n\n[cyan]App afgesloten[/cyan]\n")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]Fout: {e}[/red]\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
