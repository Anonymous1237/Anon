"""Database manager for CRUD operations"""

import logging
from datetime import datetime
from database.models import init_database, get_db_connection

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages database operations"""
    
    def __init__(self):
        init_database()
    
    def save_article(self, article_data):
        """Save article to database"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO articles 
                (title, url, description, source, published_at, scraped_at, article_hash)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                article_data.get('title'),
                article_data.get('url'),
                article_data.get('description'),
                article_data.get('source'),
                article_data.get('published_at'),
                article_data.get('scraped_at'),
                article_data.get('article_hash')
            ))
            
            conn.commit()
            conn.close()
            return True
        
        except Exception as e:
            logger.error(f"Error saving article: {str(e)}")
            return False
    
    def article_exists(self, article_hash):
        """Check if article already exists by hash"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT id FROM articles WHERE article_hash = ?', (article_hash,))
            result = cursor.fetchone()
            conn.close()
            
            return result is not None
        
        except Exception as e:
            logger.error(f"Error checking article existence: {str(e)}")
            return False
    
    def get_articles(self, limit=50, offset=0, source=None):
        """Get articles with optional filtering"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            query = 'SELECT * FROM articles'
            params = []
            
            if source:
                query += ' WHERE source = ?'
                params.append(source)
            
            query += ' ORDER BY scraped_at DESC LIMIT ? OFFSET ?'
            params.extend([limit, offset])
            
            cursor.execute(query, params)
            articles = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return articles
        
        except Exception as e:
            logger.error(f"Error getting articles: {str(e)}")
            return []
    
    def search_articles(self, query, limit=50):
        """Search articles by title or description"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            search_query = '%' + query + '%'
            cursor.execute('''
                SELECT * FROM articles 
                WHERE title LIKE ? OR description LIKE ?
                ORDER BY scraped_at DESC
                LIMIT ?
            ''', (search_query, search_query, limit))
            
            articles = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return articles
        
        except Exception as e:
            logger.error(f"Error searching articles: {str(e)}")
            return []
    
    def get_article_by_id(self, article_id):
        """Get specific article by ID"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM articles WHERE id = ?', (article_id,))
            article = cursor.fetchone()
            conn.close()
            
            return dict(article) if article else None
        
        except Exception as e:
            logger.error(f"Error getting article: {str(e)}")
            return None
    
    def get_sources(self):
        """Get all unique sources"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT DISTINCT source, COUNT(*) as count 
                FROM articles 
                GROUP BY source
            ''')
            
            sources = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return sources
        
        except Exception as e:
            logger.error(f"Error getting sources: {str(e)}")
            return []
    
    def get_statistics(self):
        """Get scraping statistics"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Total articles
            cursor.execute('SELECT COUNT(*) as count FROM articles')
            total = cursor.fetchone()['count']
            
            # Articles per source
            cursor.execute('''
                SELECT source, COUNT(*) as count 
                FROM articles 
                GROUP BY source
            ''')
            by_source = {row['source']: row['count'] for row in cursor.fetchall()}
            
            conn.close()
            
            return {
                'total_articles': total,
                'by_source': by_source
            }
        
        except Exception as e:
            logger.error(f"Error getting statistics: {str(e)}")
            return {}
    
    def delete_old_articles(self, days=30):
        """Delete articles older than specified days"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                DELETE FROM articles 
                WHERE datetime(scraped_at) < datetime('now', ? || ' days')
            ''', (f'-{days}',))
            
            conn.commit()
            deleted = cursor.rowcount
            conn.close()
            
            logger.info(f"Deleted {deleted} articles older than {days} days")
            return deleted
        
        except Exception as e:
            logger.error(f"Error deleting old articles: {str(e)}")
            return 0
