#!/usr/bin/env python3
"""
Job Application Automation Bot - Phase 1: Web Scraping

This script scrapes job postings from a target website and extracts key information
including job title, company name, and job description URL.

Author: Job Automation Bot
Date: 2024
"""

import requests
from bs4 import BeautifulSoup
import time
import json
from typing import List, Dict, Optional
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class JobScraper:
    """A class to handle web scraping of job postings."""
    
    def __init__(self, base_url: str = "https://example-job-board.com/jobs"):
        """
        Initialize the JobScraper.
        
        Args:
            base_url (str): The base URL for the job listings page
        """
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def get_page_content(self, url: str) -> Optional[BeautifulSoup]:
        """
        Fetch and parse the HTML content of a webpage.
        
        Args:
            url (str): The URL to fetch
            
        Returns:
            BeautifulSoup object if successful, None otherwise
        """
        try:
            logger.info(f"Fetching content from: {url}")
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            # Parse HTML content
            soup = BeautifulSoup(response.content, 'html.parser')
            logger.info("Successfully parsed HTML content")
            return soup
            
        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error while fetching {url}: {e}")
            return None
    
    def extract_job_listings(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """
        Extract job listing information from the parsed HTML.
        
        Args:
            soup (BeautifulSoup): Parsed HTML content
            
        Returns:
            List of dictionaries containing job information
        """
        job_listings = []
        
        try:
            # Find all job listing elements
            job_cards = soup.find_all('div', class_='job-card')
            logger.info(f"Found {len(job_cards)} job cards on the page")
            
            for job_card in job_cards:
                try:
                    # Extract job title
                    title_element = job_card.find('h1', class_='job-title')
                    job_title = title_element.get_text(strip=True) if title_element else "N/A"
                    
                    # Extract company name
                    company_element = job_card.find('span', class_='company-name')
                    company_name = company_element.get_text(strip=True) if company_element else "N/A"
                    
                    # Extract job description URL
                    link_element = job_card.find('a', class_='job-link')
                    job_description_url = link_element.get('href') if link_element else "N/A"
                    
                    # If the URL is relative, make it absolute
                    if job_description_url != "N/A" and not job_description_url.startswith('http'):
                        job_description_url = f"https://example-job-board.com{job_description_url}"
                    
                    # Create job listing dictionary
                    job_listing = {
                        'title': job_title,
                        'company': company_name,
                        'url': job_description_url
                    }
                    
                    job_listings.append(job_listing)
                    logger.debug(f"Extracted job: {job_title} at {company_name}")
                    
                except Exception as e:
                    logger.warning(f"Error extracting job from card: {e}")
                    continue
            
            logger.info(f"Successfully extracted {len(job_listings)} job listings")
            
        except Exception as e:
            logger.error(f"Error during job extraction: {e}")
        
        return job_listings
    
    def scrape_jobs(self) -> List[Dict[str, str]]:
        """
        Main method to scrape job listings from the target website.
        
        Returns:
            List of dictionaries containing job information
        """
        logger.info("Starting job scraping process...")
        
        # Get the page content
        soup = self.get_page_content(self.base_url)
        if not soup:
            logger.error("Failed to fetch page content")
            return []
        
        # Extract job listings
        job_listings = self.extract_job_listings(soup)
        
        # Log summary
        logger.info(f"Scraping completed. Found {len(job_listings)} job listings")
        
        return job_listings
    
    def save_to_json(self, job_listings: List[Dict[str, str]], filename: str = "job_listings.json"):
        """
        Save job listings to a JSON file.
        
        Args:
            job_listings (List[Dict[str, str]]): List of job listings to save
            filename (str): Name of the output JSON file
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(job_listings, f, indent=2, ensure_ascii=False)
            logger.info(f"Job listings saved to {filename}")
        except Exception as e:
            logger.error(f"Error saving to JSON: {e}")


def main():
    """Main function to run the job scraper."""
    print("🚀 Job Application Automation Bot - Phase 1: Web Scraping")
    print("=" * 60)
    
    # Initialize the scraper
    scraper = JobScraper()
    
    # Scrape jobs
    job_listings = scraper.scrape_jobs()
    
    if job_listings:
        print(f"\n✅ Successfully scraped {len(job_listings)} job listings:")
        print("-" * 60)
        
        # Display job listings
        for i, job in enumerate(job_listings, 1):
            print(f"{i}. {job['title']}")
            print(f"   Company: {job['company']}")
            print(f"   URL: {job['url']}")
            print()
        
        # Save to JSON file
        scraper.save_to_json(job_listings)
        
        print(f"💾 Job listings have been saved to 'job_listings.json'")
        
    else:
        print("❌ No job listings were found or scraping failed.")
        print("\nPossible reasons:")
        print("- The target website structure has changed")
        print("- Network connectivity issues")
        print("- The website is blocking automated requests")
        print("- The HTML structure doesn't match the expected format")


if __name__ == "__main__":
    main() 