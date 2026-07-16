"""Scrapers package - contains all news source scrapers"""

import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

from config import THREAD_POOL_SIZE, NEWS_SOURCES
from scrapers.bbc_scraper import BBCScraper
from scrapers.cnn_scraper import CNNScraper
from scrapers.techcrunch_scraper import TechCrunchScraper
from scrapers.hacker_news_scraper import HackerNewsScraper

logger = logging.getLogger(__name__)

# Map source names to scraper classes
SCRAPERS = {
    'bbc': BBCScraper,
    'cnn': CNNScraper,
    'techcrunch': TechCrunchScraper,
    'hn': HackerNewsScraper
}


def run_all_scrapers():
    """Run all enabled scrapers concurrently"""
    logger.info("Starting multi-source scraping")
    results = []
    
    with ThreadPoolExecutor(max_workers=THREAD_POOL_SIZE) as executor:
        futures = {}
        
        for source_key, source_config in NEWS_SOURCES.items():
            if source_config['enabled'] and source_key in SCRAPERS:
                scraper_class = SCRAPERS[source_key]
                future = executor.submit(run_single_scraper, source_key, scraper_class)
                futures[future] = source_key
        
        for future in as_completed(futures):
            source_key = futures[future]
            try:
                result = future.result()
                results.append(result)
                logger.info(f"Scraper for {source_key} completed: {result}")
            except Exception as e:
                logger.error(f"Scraper for {source_key} failed: {str(e)}")
    
    logger.info(f"All scrapers completed. Total articles collected: {sum(results)}")
    return sum(results)


def run_single_scraper(source_key, scraper_class):
    """Run a single scraper instance"""
    try:
        scraper = scraper_class()
        articles_count = scraper.scrape()
        return articles_count
    except Exception as e:
        logger.error(f"Error running scraper {source_key}: {str(e)}")
        raise
