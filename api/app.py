"""Flask REST API for news articles"""

import logging
from flask import Flask, request, jsonify
from flask_cors import CORS

from config import API_HOST, API_PORT, DEBUG
from database.db_manager import DatabaseManager
from utils.logger import setup_logger

logger = setup_logger(__name__)


def create_app():
    """Create and configure Flask app"""
    app = Flask(__name__)
    CORS(app)
    
    db_manager = DatabaseManager()
    
    @app.route('/api/health', methods=['GET'])
    def health():
        """Health check endpoint"""
        return jsonify({'status': 'ok'}), 200
    
    @app.route('/api/articles', methods=['GET'])
    def get_articles():
        """Get articles with optional filtering"""
        try:
            limit = request.args.get('limit', 50, type=int)
            offset = request.args.get('offset', 0, type=int)
            source = request.args.get('source', None, type=str)
            
            # Validate parameters
            limit = min(limit, 500)  # Max 500
            offset = max(offset, 0)
            
            articles = db_manager.get_articles(limit=limit, offset=offset, source=source)
            
            return jsonify({
                'success': True,
                'count': len(articles),
                'articles': articles
            }), 200
        
        except Exception as e:
            logger.error(f"Error in get_articles: {str(e)}")
            return jsonify({'success': False, 'error': str(e)}), 500
    
    @app.route('/api/articles/<int:article_id>', methods=['GET'])
    def get_article(article_id):
        """Get specific article"""
        try:
            article = db_manager.get_article_by_id(article_id)
            
            if not article:
                return jsonify({'success': False, 'error': 'Article not found'}), 404
            
            return jsonify({'success': True, 'article': article}), 200
        
        except Exception as e:
            logger.error(f"Error in get_article: {str(e)}")
            return jsonify({'success': False, 'error': str(e)}), 500
    
    @app.route('/api/articles/search', methods=['GET'])
    def search_articles():
        """Search articles by keyword"""
        try:
            query = request.args.get('q', '', type=str)
            limit = request.args.get('limit', 50, type=int)
            
            if not query:
                return jsonify({'success': False, 'error': 'Search query required'}), 400
            
            articles = db_manager.search_articles(query, limit=limit)
            
            return jsonify({
                'success': True,
                'query': query,
                'count': len(articles),
                'articles': articles
            }), 200
        
        except Exception as e:
            logger.error(f"Error in search_articles: {str(e)}")
            return jsonify({'success': False, 'error': str(e)}), 500
    
    @app.route('/api/sources', methods=['GET'])
    def get_sources():
        """Get all news sources"""
        try:
            sources = db_manager.get_sources()
            
            return jsonify({
                'success': True,
                'count': len(sources),
                'sources': sources
            }), 200
        
        except Exception as e:
            logger.error(f"Error in get_sources: {str(e)}")
            return jsonify({'success': False, 'error': str(e)}), 500
    
    @app.route('/api/stats', methods=['GET'])
    def get_stats():
        """Get scraping statistics"""
        try:
            stats = db_manager.get_statistics()
            
            return jsonify({
                'success': True,
                'statistics': stats
            }), 200
        
        except Exception as e:
            logger.error(f"Error in get_stats: {str(e)}")
            return jsonify({'success': False, 'error': str(e)}), 500
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors"""
        return jsonify({'success': False, 'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        logger.error(f"Internal server error: {str(error)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500
    
    return app


if __name__ == '__main__':
    app = create_app()
    logger.info(f"Starting API on {API_HOST}:{API_PORT}")
    app.run(host=API_HOST, port=API_PORT, debug=DEBUG)
