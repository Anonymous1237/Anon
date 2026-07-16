.PHONY: help install dev run test lint clean docs

help:
	@echo "News Scraper Bot - Available Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make install           - Install dependencies"
	@echo "  make dev              - Setup development environment"
	@echo ""
	@echo "Running:"
	@echo "  make run              - Run the bot with scheduler"
	@echo "  make api              - Run REST API server"
	@echo "  make scrape-once      - Run scrapers once"
	@echo ""
	@echo "Testing:"
	@echo "  make test             - Run all tests"
	@echo "  make test-coverage    - Run tests with coverage"
	@echo "  make lint             - Run linting"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean            - Clean up generated files"
	@echo "  make docs             - Generate documentation"


install:
	pip install -r requirements.txt

dev: install
	pip install pytest pytest-cov black flake8
	cp .env.example .env

run:
	python main.py

api:
	python -m api.app

scrape-once:
	python -c "from scrapers import run_all_scrapers; run_all_scrapers()"

test:
	python -m pytest tests/ -v

test-coverage:
	python -m pytest tests/ -v --cov=. --cov-report=html

lint:
	black --check .
	flake8 .

format:
	black .

clean:
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -exec rm -rf {} +
	find . -type d -name '.pytest_cache' -exec rm -rf {} +
	find . -type d -name '.coverage' -exec rm -rf {} +
	find . -type d -name 'htmlcov' -exec rm -rf {} +

db-reset:
	rm -f articles.db

db-cleanup:
	python -c "from database.db_manager import DatabaseManager; db = DatabaseManager(); db.delete_old_articles(days=30)"
