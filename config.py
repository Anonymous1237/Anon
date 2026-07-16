import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Database configuration
DATABASE_PATH = os.getenv('NEWS_SCRAPER_DB_PATH', str(BASE_DIR / 'articles.db'))

# Logging configuration
LOG_LEVEL = os.getenv('NEWS_SCRAPER_LOG_LEVEL', 'INFO')
LOG_DIR = BASE_DIR / 'logs'
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / 'news_scraper.log'

# Scheduler configuration
SCHEDULER_INTERVAL_MINUTES = int(os.getenv('SCRAPER_INTERVAL_MINUTES', '60'))
TIMEZONE = 'UTC'

# API configuration
API_PORT = int(os.getenv('NEWS_SCRAPER_API_PORT', '5000'))
API_HOST = '0.0.0.0'
DEBUG = os.getenv('FLASK_DEBUG', 'False') == 'True'

# News sources configuration
NEWS_SOURCES = {
    'bbc': {
        'name': 'BBC News',
        'url': 'https://www.bbc.com/news',
        'enabled': True
    },
    'cnn': {
        'name': 'CNN',
        'url': 'https://www.cnn.com',
        'enabled': True
    },
    'techcrunch': {
        'name': 'TechCrunch',
        'url': 'https://techcrunch.com',
        'enabled': True
    },
    'hn': {
        'name': 'Hacker News',
        'url': 'https://news.ycombinator.com',
        'enabled': True
    }
}

# Scraping configuration
REQUEST_TIMEOUT = 10
MAX_ARTICLES_PER_SOURCE = 50
THREAD_POOL_SIZE = 4

# Content filtering keywords
KEYWORDS_FILTER = [
    'technology',
    'science',
    'business',
    'politics',
    'health'
]

# User-Agent for requests
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'

# Duplicate detection
DUPLICATE_CHECK_ENABLED = True
DUPLICATE_CHECK_FIELDS = ['title', 'url']  # Fields to check for duplicates
