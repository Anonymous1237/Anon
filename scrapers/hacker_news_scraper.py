"""Hacker News scraper"""

import logging
from datetime import datetime
from scrapers.base_scraper import BaseScraper

logger = logging.getLogger(__name__)


class HackerNewsScraper(BaseScraper):
    """Scraper for Hacker News"""
    
    def get_source_url(self):
        return 'https://news.ycombinator.com'
    
    def parse_articles(self, soup):
        """Extract articles from Hacker News"""
        articles = []
        
        try:
            # Hacker News uses a specific structure with .titleline
            titlelines = soup.find_all('span', {'class': 'titleline'})
            
            for titleline in titlelines[:50]:
                try:
                    link = titleline.find('a')
                    if not link:
                        continue
                    
                    title = link.get_text(strip=True)
                    url = link.get('href', '')
                    
                    # Filter out Ask HN, Show HN, etc. - we want external links
                    if not url or url.startswith('item?'):
                        # This is an internal HN link
                        url = f"https://news.ycombinator.com/{url}"
                    
                    if title and url:
                        article = {
                            'title': title,
                            'url': url,
                            'description': title,
                            'published_at': datetime.utcnow().isoformat(),
                            'source_url': self.get_source_url()
                        }
                        articles.append(article)
                except Exception as e:
                    logger.debug(f"Error parsing Hacker News article: {str(e)}")
                    continue
        
        except Exception as e:
            logger.error(f"Hacker News scraper parsing error: {str(e)}")
        
        return articles
