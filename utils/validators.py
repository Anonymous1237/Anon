"""Input validation utilities"""

import logging
from urllib.parse import urlparse

logger = logging.getLogger(__name__)


def validate_article(article):
    """Validate article data"""
    # Required fields
    required_fields = ['title', 'url', 'source']
    
    for field in required_fields:
        if field not in article or not article[field]:
            logger.warning(f"Article missing required field: {field}")
            return False
    
    # Validate URL
    if not is_valid_url(article['url']):
        logger.warning(f"Invalid URL: {article['url']}")
        return False
    
    # Validate title length
    if len(article['title']) < 5 or len(article['title']) > 500:
        logger.warning(f"Invalid title length: {len(article['title'])}")
        return False
    
    return True


def is_valid_url(url):
    """Validate URL format"""
    try:
        result = urlparse(url)
        return all([result.scheme in ('http', 'https'), result.netloc])
    except Exception:
        return False


def is_valid_email(email):
    """Validate email format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
