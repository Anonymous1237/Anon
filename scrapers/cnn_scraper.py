"""CNN News scraper"""

import logging
from datetime import datetime
from scrapers.base_scraper import BaseScraper

logger = logging.getLogger(__name__)


class CNNScraper(BaseScraper):
    """Scraper for CNN"""
    
    def get_source_url(self):
        return 'https://www.cnn.com'
    
    def parse_articles(self, soup):
        """Extract articles from CNN homepage"""
        articles = []
        
        try:
            # CNN article containers - search for article links
            article_links = soup.find_all('a', {'data-link-type': 'text'})
            
            for link in article_links[:50]:
                try:
                    title = link.get_text(strip=True)
                    url = link.get('href', '')
                    
                    # Ensure URL is absolute
                    if url and not url.startswith('http'):
                        url = 'https://www.cnn.com' + url
                    
                    if title and url and '/cnn/' not in url:  # Filter out CNN generic links
                        article = {
                            'title': title,
                            'url': url,
                            'description': title,
                            'published_at': datetime.utcnow().isoformat(),
                            'source_url': self.get_source_url()
                        }
                        articles.append(article)
                except Exception as e:
                    logger.debug(f"Error parsing CNN article: {str(e)}")
                    continue
        
        except Exception as e:
            logger.error(f"CNN scraper parsing error: {str(e)}")
        
        return articles
