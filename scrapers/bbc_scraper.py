"""BBC News scraper"""

import logging
from datetime import datetime
from scrapers.base_scraper import BaseScraper

logger = logging.getLogger(__name__)


class BBCScraper(BaseScraper):
    """Scraper for BBC News"""
    
    def get_source_url(self):
        return 'https://www.bbc.com/news'
    
    def parse_articles(self, soup):
        """Extract articles from BBC News homepage"""
        articles = []
        
        try:
            # BBC News article containers
            article_containers = soup.find_all('a', {'data-testid': 'internal-link'})
            
            for container in article_containers[:50]:
                try:
                    title = container.get_text(strip=True)
                    url = container.get('href', '')
                    
                    # Ensure URL is absolute
                    if url and not url.startswith('http'):
                        url = 'https://www.bbc.com' + url
                    
                    if title and url:
                        article = {
                            'title': title,
                            'url': url,
                            'description': title,  # BBC doesn't provide summary on homepage
                            'published_at': datetime.utcnow().isoformat(),
                            'source_url': self.get_source_url()
                        }
                        articles.append(article)
                except Exception as e:
                    logger.debug(f"Error parsing BBC article: {str(e)}")
                    continue
        
        except Exception as e:
            logger.error(f"BBC scraper parsing error: {str(e)}")
        
        return articles
