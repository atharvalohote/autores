#!/usr/bin/env python3
"""
Test script for the Job Scraper using local HTML file.
This allows testing the scraper functionality without hitting external websites.
"""

import os
from bs4 import BeautifulSoup
from job_scraper import JobScraper


class LocalTestScraper(JobScraper):
    """Extended JobScraper class for testing with local files."""
    
    def __init__(self, html_file_path: str = "test_job_board.html"):
        """
        Initialize the LocalTestScraper.
        
        Args:
            html_file_path (str): Path to the local HTML file for testing
        """
        super().__init__()
        self.html_file_path = html_file_path
    
    def get_page_content(self, url: str = None) -> BeautifulSoup:
        """
        Override to read from local HTML file instead of making HTTP requests.
        
        Args:
            url (str): Ignored for local testing
            
        Returns:
            BeautifulSoup object parsed from local HTML file
        """
        try:
            if not os.path.exists(self.html_file_path):
                raise FileNotFoundError(f"Test HTML file not found: {self.html_file_path}")
            
            with open(self.html_file_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # Parse HTML content
            soup = BeautifulSoup(html_content, 'html.parser')
            print(f"✅ Successfully loaded and parsed local HTML file: {self.html_file_path}")
            return soup
            
        except Exception as e:
            print(f"❌ Error reading local HTML file: {e}")
            return None


def test_local_scraping():
    """Test the scraper with local HTML file."""
    print("🧪 Testing Job Scraper with Local HTML File")
    print("=" * 50)
    
    # Initialize the local test scraper
    scraper = LocalTestScraper()
    
    # Scrape jobs from local file
    job_listings = scraper.scrape_jobs()
    
    if job_listings:
        print(f"\n✅ Successfully scraped {len(job_listings)} job listings from local file:")
        print("-" * 50)
        
        # Display job listings
        for i, job in enumerate(job_listings, 1):
            print(f"{i}. {job['title']}")
            print(f"   Company: {job['company']}")
            print(f"   URL: {job['url']}")
            print()
        
        # Save to JSON file
        scraper.save_to_json(job_listings, "test_job_listings.json")
        
        print(f"💾 Test job listings have been saved to 'test_job_listings.json'")
        
        # Verify the data structure
        print("\n🔍 Data Structure Verification:")
        print(f"   - Total jobs found: {len(job_listings)}")
        print(f"   - Expected jobs: 5")
        print(f"   - Data format: List of dictionaries with keys: {list(job_listings[0].keys()) if job_listings else 'N/A'}")
        
    else:
        print("❌ No job listings were found or scraping failed.")


if __name__ == "__main__":
    test_local_scraping() 