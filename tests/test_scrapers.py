"""Tests for scrapers"""

import pytest
from unittest.mock import Mock, patch
from scrapers.base_scraper import BaseScraper
from scrapers.bbc_scraper import BBCScraper


class TestBaseScraper:
    """Test base scraper functionality"""
    
    def test_generate_article_hash(self):
        """Test article hash generation"""
        scraper = BBCScraper()
        hash1 = scraper.generate_article_hash('Test Title', 'https://example.com')
        hash2 = scraper.generate_article_hash('Test Title', 'https://example.com')
        hash3 = scraper.generate_article_hash('Different Title', 'https://example.com')
        
        assert hash1 == hash2
        assert hash1 != hash3
    
    def test_process_article(self):
        """Test article processing"""
        scraper = BBCScraper()
        article_data = {
            'title': 'Test Article',
            'url': 'https://example.com/article',
            'description': 'Test description'
        }
        
        processed = scraper.process_article(article_data)
        
        assert processed is not None
        assert 'article_hash' in processed
        assert 'source' in processed
        assert processed['source'] == 'BBCScraper'


class TestBBCScraper:
    """Test BBC scraper"""
    
    def test_get_source_url(self):
        """Test source URL"""
        scraper = BBCScraper()
        url = scraper.get_source_url()
        assert url == 'https://www.bbc.com/news'
