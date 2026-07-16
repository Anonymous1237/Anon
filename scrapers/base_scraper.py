"""Base class for all news scrapers"""

from abc import ABC, abstractmethod
from datetime import datetime
import logging
import hashlib

import requests
from bs4 import BeautifulSoup

from config import REQUEST_TIMEOUT, USER_AGENT, MAX_ARTICLES_PER_SOURCE
from database.db_manager import DatabaseManager
from utils.text_processing import clean_text, extract_summary
from utils.validators import validate_article

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    """Abstract base class for news scrapers"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': USER_AGENT})
        self.db_manager = DatabaseManager()
        self.source_name = self.__class__.__name__
        self.articles_scraped = 0
    
    @abstractmethod
    def get_source_url(self):
        """Return the base URL of the news source"""
        pass
    
    @abstractmethod
    def parse_articles(self, soup):
        """Parse HTML and extract articles. Must return list of dicts with article data"""
        pass
    
    def fetch_page(self, url):
        """Fetch and parse a webpage"""
        try:
            logger.info(f"{self.source_name}: Fetching {url}")
            response = self.session.get(url, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except requests.RequestException as e:
            logger.error(f"{self.source_name}: Failed to fetch {url}: {str(e)}")
            return None
    
    def generate_article_hash(self, title, url):
        """Generate a hash for duplicate detection"""
        content = f"{title}{url}"
        return hashlib.md5(content.encode()).hexdigest()
    
    def process_article(self, article_data):
        """Process and validate article data"""
        # Clean text fields
        article_data['title'] = clean_text(article_data.get('title', ''))
        article_data['description'] = clean_text(article_data.get('description', ''))
        
        # Set source and timestamp
        article_data['source'] = self.source_name
        article_data['scraped_at'] = datetime.utcnow().isoformat()
        
        # Generate article hash for duplicate detection
        article_data['article_hash'] = self.generate_article_hash(
            article_data['title'],
            article_data['url']
        )
        
        # Validate article
        if validate_article(article_data):
            return article_data
        return None
    
    def save_articles(self, articles):
        """Save articles to database, avoiding duplicates"""
        saved_count = 0
        
        for article in articles[:MAX_ARTICLES_PER_SOURCE]:
            processed = self.process_article(article)
            
            if processed:
                # Check if article already exists
                if not self.db_manager.article_exists(processed['article_hash']):
                    if self.db_manager.save_article(processed):
                        saved_count += 1
                        logger.debug(f"{self.source_name}: Saved article: {processed['title'][:50]}...")
                else:
                    logger.debug(f"{self.source_name}: Duplicate article skipped: {processed['title'][:50]}...")
        
        return saved_count
    
    def scrape(self):
        """Main scraping method - template method pattern"""
        logger.info(f"{self.source_name}: Starting scrape")
        
        try:
            url = self.get_source_url()
            soup = self.fetch_page(url)
            
            if soup is None:
                return 0
            
            articles = self.parse_articles(soup)
            logger.info(f"{self.source_name}: Found {len(articles)} articles")
            
            saved_count = self.save_articles(articles)
            logger.info(f"{self.source_name}: Saved {saved_count} new articles")
            
            self.articles_scraped = saved_count
            return saved_count
        
        except Exception as e:
            logger.error(f"{self.source_name}: Scraping failed: {str(e)}")
            return 0
        
        finally:
            self.session.close()
    
    def __del__(self):
        """Cleanup"""
        try:
            self.session.close()
        except:
            pass
