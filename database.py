"""
Database module voor het opslaan van nieuwsartikelen
"""

import sqlite3
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import config


class NewsDatabase:
    def __init__(self, db_name: str = config.DATABASE_NAME):
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        """Initialiseer de database met de benodigde tabellen"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS articles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT NOT NULL,
                title TEXT NOT NULL,
                link TEXT UNIQUE NOT NULL,
                description TEXT,
                published_date TEXT,
                fetched_date TEXT NOT NULL,
                read INTEGER DEFAULT 0
            )
        ''')

        conn.commit()
        conn.close()

    def add_article(self, source: str, title: str, link: str,
                   description: str, published_date: str) -> bool:
        """Voeg een nieuw artikel toe aan de database"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            fetched_date = datetime.now().isoformat()

            cursor.execute('''
                INSERT INTO articles (source, title, link, description,
                                    published_date, fetched_date)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (source, title, link, description, published_date, fetched_date))

            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            # Artikel bestaat al
            return False
        except Exception as e:
            print(f"Fout bij toevoegen artikel: {e}")
            return False

    def get_recent_articles(self, days: int = 1,
                          source: Optional[str] = None) -> List[Dict]:
        """Haal recente artikelen op"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()

        if source:
            cursor.execute('''
                SELECT id, source, title, link, description,
                       published_date, fetched_date, read
                FROM articles
                WHERE fetched_date >= ? AND source = ?
                ORDER BY fetched_date DESC
            ''', (cutoff_date, source))
        else:
            cursor.execute('''
                SELECT id, source, title, link, description,
                       published_date, fetched_date, read
                FROM articles
                WHERE fetched_date >= ?
                ORDER BY fetched_date DESC
            ''', (cutoff_date,))

        columns = ['id', 'source', 'title', 'link', 'description',
                  'published_date', 'fetched_date', 'read']
        articles = [dict(zip(columns, row)) for row in cursor.fetchall()]

        conn.close()
        return articles

    def mark_as_read(self, article_id: int):
        """Markeer een artikel als gelezen"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE articles SET read = 1 WHERE id = ?
        ''', (article_id,))

        conn.commit()
        conn.close()

    def clean_old_articles(self, days: int = config.DAYS_TO_KEEP_ARTICLES):
        """Verwijder oude artikelen"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()

        cursor.execute('''
            DELETE FROM articles WHERE fetched_date < ?
        ''', (cutoff_date,))

        deleted_count = cursor.rowcount
        conn.commit()
        conn.close()

        return deleted_count

    def get_statistics(self) -> Dict:
        """Haal statistieken op over de database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('SELECT COUNT(*) FROM articles')
        total_articles = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(*) FROM articles WHERE read = 1')
        read_articles = cursor.fetchone()[0]

        cursor.execute('''
            SELECT source, COUNT(*) as count
            FROM articles
            GROUP BY source
            ORDER BY count DESC
        ''')
        articles_per_source = dict(cursor.fetchall())

        conn.close()

        return {
            'total_articles': total_articles,
            'read_articles': read_articles,
            'unread_articles': total_articles - read_articles,
            'articles_per_source': articles_per_source
        }
