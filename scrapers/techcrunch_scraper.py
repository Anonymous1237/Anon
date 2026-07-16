"""TechCrunch scraper"""

import logging
from datetime import datetime
from scrapers.base_scraper import BaseScraper

logger = logging.getLogger(__name__)


class TechCrunchScraper(BaseScraper):
    """Scraper for TechCrunch"""
    
    def get_source_url(self):
        return 'https://techcrunch.com'
    
    def parse_articles(self, soup):
        """Extract articles from TechCrunch homepage"""
        articles = []
        
        try:
            # TechCrunch article containers
            article_containers = soup.find_all('div', {'class': 'post-block'})
            
            if not article_containers:
                # Try alternative selectors
                article_containers = soup.find_all('article')
            
            for container in article_containers[:50]:
                try:
                    # Find title and link
                    title_elem = container.find('h2', {'class': 'post-block__title'}) or container.find('h3')
                    if not title_elem:
                        continue
                    
                    title = title_elem.get_text(strip=True)
                    link_elem = title_elem.find_parent('a') or container.find('a')
                    url = link_elem.get('href', '') if link_elem else ''
                    
                    # Try to find description/summary
                    description_elem = container.find('p', {'class': 'post-block__content'})
                    description = description_elem.get_text(strip=True) if description_elem else title
                    
                    if title and url:
                        article = {
                            'title': title,
                            'url': url,
                            'description': description,
                            'published_at': datetime.utcnow().isoformat(),
                            'source_url': self.get_source_url()
                        }
                        articles.append(article)
                except Exception as e:
                    logger.debug(f"Error parsing TechCrunch article: {str(e)}")
                    continue
        
        except Exception as e:
            logger.error(f"TechCrunch scraper parsing error: {str(e)}")
        
        return articles
