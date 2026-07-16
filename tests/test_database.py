"""Tests for database operations"""

import pytest
import tempfile
import os
from datetime import datetime
from database.db_manager import DatabaseManager
from database.models import init_database


class TestDatabaseManager:
    """Test database manager"""
    
    @pytest.fixture
    def db_manager(self):
        """Create temporary database for testing"""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            os.environ['DATABASE_PATH'] = db_path
            
            manager = DatabaseManager()
            yield manager
    
    def test_save_article(self, db_manager):
        """Test saving article"""
        article_data = {
            'title': 'Test Article',
            'url': 'https://example.com/article',
            'description': 'Test description',
            'source': 'TestSource',
            'published_at': datetime.utcnow().isoformat(),
            'scraped_at': datetime.utcnow().isoformat(),
            'article_hash': 'hash123'
        }
        
        result = db_manager.save_article(article_data)
        assert result is True
    
    def test_article_exists(self, db_manager):
        """Test checking article existence"""
        article_hash = 'test_hash_123'
        article_data = {
            'title': 'Test Article',
            'url': 'https://example.com/article',
            'description': 'Test description',
            'source': 'TestSource',
            'published_at': datetime.utcnow().isoformat(),
            'scraped_at': datetime.utcnow().isoformat(),
            'article_hash': article_hash
        }
        
        db_manager.save_article(article_data)
        exists = db_manager.article_exists(article_hash)
        assert exists is True
