"""Text processing utilities"""

import re
from html import unescape


def clean_text(text):
    """Clean and normalize text"""
    if not text:
        return ''
    
    # Decode HTML entities
    text = unescape(text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Remove special characters but keep alphanumeric, spaces, and punctuation
    text = re.sub(r'[^a-zA-Z0-9\s\-.,!?():]', '', text)
    
    return text


def extract_summary(text, max_length=200):
    """Extract summary from text"""
    if not text:
        return ''
    
    text = clean_text(text)
    
    if len(text) > max_length:
        # Find the last space before max_length
        truncated = text[:max_length]
        last_space = truncated.rfind(' ')
        if last_space > max_length * 0.7:  # Only truncate if we find a space reasonably close
            text = truncated[:last_space] + '...'
        else:
            text = truncated + '...'
    
    return text


def get_domain_from_url(url):
    """Extract domain from URL"""
    if not url:
        return ''
    
    # Remove protocol
    domain = url.replace('https://', '').replace('http://', '')
    # Get first part (domain)
    domain = domain.split('/')[0]
    return domain


def slugify(text):
    """Convert text to URL-friendly slug"""
    text = clean_text(text).lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text
