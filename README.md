# News Scraper Bot

A comprehensive news scraping bot that collects articles from multiple news sources, processes them, and stores them in a database.

## Features

- **Multi-source scraping**: Collects news from multiple news websites
- **Content extraction**: Extracts headlines, summaries, links, and publication dates
- **Database storage**: Stores articles in SQLite for querying and analysis
- **Scheduled runs**: Automatically scrapes news on a configurable schedule
- **Duplicate detection**: Prevents storing duplicate articles
- **Content filtering**: Filter articles by keywords and categories
- **API endpoint**: REST API to query stored articles
- **Logging**: Comprehensive logging for monitoring and debugging

## Project Structure

```
.
├── main.py                 # Entry point and scheduler
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── scrapers/
│   ├── __init__.py
│   ├── base_scraper.py   # Abstract base class for scrapers
│   ├── bbc_scraper.py    # BBC News scraper
│   ├── cnn_scraper.py    # CNN scraper
│   ├── techcrunch_scraper.py  # TechCrunch scraper
│   └── hacker_news_scraper.py # Hacker News scraper
├── database/
│   ├── __init__.py
│   ├── models.py         # Database models and schema
│   └── db_manager.py     # Database operations
├── api/
│   ├── __init__.py
│   └── app.py           # Flask REST API
├── utils/
│   ├── __init__.py
│   ├── logger.py        # Logging configuration
│   ├── text_processing.py  # Text cleaning and processing
│   └── validators.py    # Input validation
├── tests/
│   ├── __init__.py
│   ├── test_scrapers.py
│   └── test_database.py
└── logs/               # Log files directory
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Anonymous1237/Anon.git
cd Anon
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Edit `config.py` to customize:
- News sources and URLs
- Scraping schedule (in minutes)
- Database location
- API port
- Logging level
- Keywords to filter articles

## Usage

### Run the scraper bot with scheduler:
```bash
python main.py
```

### Run scrapers once:
```bash
python -m scrapers.bbc_scraper
python -m scrapers.cnn_scraper
```

### Start the REST API:
```bash
python -m api.app
```

The API will be available at `http://localhost:5000`

### API Endpoints

- `GET /api/articles` - Get all articles with optional filters
- `GET /api/articles/<id>` - Get specific article
- `GET /api/articles/search?q=keyword` - Search articles
- `GET /api/sources` - Get list of news sources
- `GET /api/stats` - Get scraping statistics

## Running Tests

```bash
python -m pytest tests/
```

## Environment Variables

```bash
NEWS_SCRAPER_DB_PATH=./articles.db
NEWS_SCRAPER_LOG_LEVEL=INFO
NEWS_SCRAPER_API_PORT=5000
```

## License

MIT License
