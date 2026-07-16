#!/usr/bin/env python3
"""
News Scraper Bot - Main Entry Point
Schedules and runs news scrapers at regular intervals
"""

import sys
import time
import signal
from pathlib import Path

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

from utils.logger import setup_logger
from config import SCHEDULER_INTERVAL_MINUTES, TIMEZONE
from scrapers import run_all_scrapers
from api.app import create_app

logger = setup_logger(__name__)


class NewsScraperBot:
    """Main bot class to manage scraping and API"""
    
    def __init__(self):
        self.scheduler = BackgroundScheduler(timezone=TIMEZONE)
        self.app = None
        self.running = False
    
    def setup_scheduler(self):
        """Configure the scheduler with scraping jobs"""
        logger.info(f"Setting up scheduler with {SCHEDULER_INTERVAL_MINUTES} minute interval")
        
        # Add job to run all scrapers
        self.scheduler.add_job(
            func=run_all_scrapers,
            trigger=IntervalTrigger(minutes=SCHEDULER_INTERVAL_MINUTES),
            id='scrape_all_news',
            name='Scrape all news sources',
            replace_existing=True
        )
        
        logger.info("Scheduler setup complete")
    
    def signal_handler(self, sig, frame):
        """Handle shutdown signals gracefully"""
        logger.info(f"Received signal {sig}, shutting down...")
        self.stop()
        sys.exit(0)
    
    def start(self):
        """Start the bot"""
        logger.info("Starting News Scraper Bot...")
        self.running = True
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
        # Setup scheduler
        self.setup_scheduler()
        self.scheduler.start()
        
        # Run initial scrape
        logger.info("Running initial scrape...")
        run_all_scrapers()
        
        # Keep the bot running
        logger.info("News Scraper Bot is running. Press Ctrl+C to stop.")
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()
    
    def stop(self):
        """Stop the bot gracefully"""
        logger.info("Stopping News Scraper Bot...")
        self.running = False
        if self.scheduler.running:
            self.scheduler.shutdown()
        logger.info("News Scraper Bot stopped")


def main():
    """Main entry point"""
    bot = NewsScraperBot()
    bot.start()


if __name__ == '__main__':
    main()
