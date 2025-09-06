#!/usr/bin/env python3
"""
Multi-Platform Job Application Automation Bot

This script scrapes job postings from multiple major job platforms including:
- LinkedIn Jobs
- Indeed
- Glassdoor
- ZipRecruiter
- Monster
- CareerBuilder
- SimplyHired
- AngelList (for startup jobs)

Author: Job Automation Bot
Date: 2024
"""

import requests
from bs4 import BeautifulSoup
import time
import json
import re
from typing import List, Dict, Optional, Tuple
import logging
from urllib.parse import urljoin, urlparse, parse_qs
from datetime import datetime
import random

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MultiPlatformJobScraper:
    """A comprehensive scraper for multiple job platforms."""
    
    def __init__(self):
        """Initialize the multi-platform job scraper."""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
        
        # Platform configurations
        self.platforms = {
            'linkedin': {
                'name': 'LinkedIn Jobs',
                'base_url': 'https://www.linkedin.com/jobs/search/',
                'search_params': {
                    'keywords': 'python developer',
                    'location': 'United States',
                    'f_TPR': 'r86400',  # Last 24 hours
                    'f_WT': '2',  # Remote
                    'position': 1,
                    'pageNum': 0
                },
                'selectors': {
                    'job_cards': 'div.base-card',
                    'title': 'h3.base-search-card__title',
                    'company': 'h4.base-search-card__subtitle',
                    'location': 'span.job-search-card__location',
                    'url': 'a.base-card__full-link',
                    'posted_date': 'time.job-search-card__listdate'
                }
            },
            'indeed': {
                'name': 'Indeed',
                'base_url': 'https://www.indeed.com/jobs',
                'search_params': {
                    'q': 'python developer',
                    'l': 'United States',
                    'fromage': '1',  # Last 24 hours
                    'remotejob': '1',  # Remote jobs
                    'start': 0
                },
                'selectors': {
                    'job_cards': 'div.job_seen_beacon',
                    'title': 'h2.jobTitle span[title]',
                    'company': 'span[data-testid="company-name"]',
                    'location': 'div[data-testid="text-location"]',
                    'url': 'h2.jobTitle a',
                    'posted_date': 'span[data-testid="job-age"]'
                }
            },
            'glassdoor': {
                'name': 'Glassdoor',
                'base_url': 'https://www.glassdoor.com/Job/',
                'search_params': {
                    'sc.keyword': 'python developer',
                    'locT': 'N',
                    'locId': '1',  # United States
                    'jobType': 'fulltime',
                    'fromAge': '1',  # Last 24 hours
                    'minSalary': '0',
                    'includeNoSalaryJobs': 'true',
                    'radius': '100',
                    'cityId': '-1',
                    'minExperience': '0',
                    'companyId': '-1',
                    'minEquity': '0',
                    'industryId': '-1',
                    'sgocId': '-1',
                    'seniorityType': 'all',
                    'companyId': '-1',
                    'employerSizes': '0',
                    'applicationType': '0',
                    'remoteWorkType': '1'
                },
                'selectors': {
                    'job_cards': 'li.react-job-listing',
                    'title': 'a.jobLink span[data-test="job-link-text"]',
                    'company': 'a.job-search-key-l2wjgv',
                    'location': 'span.loc',
                    'url': 'a.jobLink',
                    'posted_date': 'span.djob'
                }
            },
            'ziprecruiter': {
                'name': 'ZipRecruiter',
                'base_url': 'https://www.ziprecruiter.com/candidate/search',
                'search_params': {
                    'search': 'python developer',
                    'location': 'United States',
                    'radius': '25',
                    'days': '1'
                },
                'selectors': {
                    'job_cards': 'div.job_result',
                    'title': 'h2.job_title',
                    'company': 'span.hiring_company',
                    'location': 'span.location',
                    'url': 'h2.job_title a',
                    'posted_date': 'span.posted_date'
                }
            },
            'monster': {
                'name': 'Monster',
                'base_url': 'https://www.monster.com/jobs/search/',
                'search_params': {
                    'q': 'python developer',
                    'where': 'United States',
                    'tm': '1',  # Last 24 hours
                    'stpage': 1,
                    'page': 1
                },
                'selectors': {
                    'job_cards': 'div.job-cardstyle__JobCardComponent',
                    'title': 'h3.title',
                    'company': 'div.company',
                    'location': 'div.location',
                    'url': 'h3.title a',
                    'posted_date': 'div.meta'
                }
            }
        }
        
        # Rate limiting and delays
        self.delay_between_requests = (2, 5)  # Random delay between 2-5 seconds
        self.max_pages_per_platform = 5  # Limit pages to avoid being blocked
    
    def _add_delay(self):
        """Add a random delay between requests to avoid being blocked."""
        delay = random.uniform(*self.delay_between_requests)
        time.sleep(delay)
    
    def _build_search_url(self, platform: str, search_params: Dict) -> str:
        """
        Build the search URL for a specific platform.
        
        Args:
            platform (str): Platform name
            search_params (Dict): Search parameters
            
        Returns:
            str: Complete search URL
        """
        platform_config = self.platforms[platform]
        base_url = platform_config['base_url']
        
        if platform == 'linkedin':
            # LinkedIn has a specific URL structure
            keywords = search_params.get('keywords', '').replace(' ', '%20')
            location = search_params.get('location', '').replace(' ', '%20')
            return f"{base_url}?keywords={keywords}&location={location}&f_TPR=r86400&f_WT=2"
        elif platform == 'indeed':
            # Indeed uses query parameters
            params = '&'.join([f"{k}={v}" for k, v in search_params.items()])
            return f"{base_url}?{params}"
        else:
            # Other platforms
            params = '&'.join([f"{k}={v}" for k, v in search_params.items()])
            return f"{base_url}?{params}"
    
    def scrape_platform(self, platform: str, search_params: Dict) -> List[Dict[str, str]]:
        """
        Scrape jobs from a specific platform.
        
        Args:
            platform (str): Platform name to scrape
            search_params (Dict): Search parameters
            
        Returns:
            List[Dict[str, str]]: List of job listings
        """
        if platform not in self.platforms:
            logger.error(f"Unsupported platform: {platform}")
            return []
        
        platform_config = self.platforms[platform]
        logger.info(f"Starting to scrape {platform_config['name']}")
        
        job_listings = []
        page = 1
        
        try:
            while page <= self.max_pages_per_platform:
                # Build search URL for current page
                current_params = search_params.copy()
                if platform == 'linkedin':
                    current_params['pageNum'] = page - 1
                elif platform == 'indeed':
                    current_params['start'] = (page - 1) * 10
                else:
                    current_params['page'] = page
                
                search_url = self._build_search_url(platform, current_params)
                logger.info(f"Scraping page {page} from {platform_config['name']}: {search_url}")
                
                # Fetch page content
                response = self.session.get(search_url, timeout=15)
                if response.status_code != 200:
                    logger.warning(f"Failed to fetch page {page} from {platform}: {response.status_code}")
                    break
                
                # Parse HTML
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract job listings
                page_jobs = self._extract_jobs_from_page(soup, platform_config['selectors'], platform)
                
                if not page_jobs:
                    logger.info(f"No more jobs found on page {page} for {platform}")
                    break
                
                job_listings.extend(page_jobs)
                logger.info(f"Found {len(page_jobs)} jobs on page {page} for {platform}")
                
                # Add delay before next request
                self._add_delay()
                page += 1
                
        except Exception as e:
            logger.error(f"Error scraping {platform}: {e}")
        
        logger.info(f"Completed scraping {platform_config['name']}. Total jobs found: {len(job_listings)}")
        return job_listings
    
    def _extract_jobs_from_page(self, soup: BeautifulSoup, selectors: Dict, platform: str) -> List[Dict[str, str]]:
        """
        Extract job listings from a single page.
        
        Args:
            soup (BeautifulSoup): Parsed HTML content
            selectors (Dict): CSS selectors for the platform
            platform (str): Platform name
            
        Returns:
            List[Dict[str, str]]: List of job listings from the page
        """
        jobs = []
        
        try:
            job_cards = soup.select(selectors['job_cards'])
            
            for card in job_cards:
                try:
                    # Extract job information
                    job_info = self._extract_job_info(card, selectors, platform)
                    if job_info:
                        jobs.append(job_info)
                        
                except Exception as e:
                    logger.debug(f"Error extracting job from card: {e}")
                    continue
                    
        except Exception as e:
            logger.error(f"Error extracting jobs from page: {e}")
        
        return jobs
    
    def _extract_job_info(self, card, selectors: Dict, platform: str) -> Optional[Dict[str, str]]:
        """
        Extract individual job information from a job card.
        
        Args:
            card: BeautifulSoup element representing a job card
            selectors (Dict): CSS selectors for the platform
            platform (str): Platform name
            
        Returns:
            Optional[Dict[str, str]]: Job information dictionary
        """
        try:
            # Extract title
            title_elem = card.select_one(selectors['title'])
            title = title_elem.get_text(strip=True) if title_elem else "N/A"
            
            # Extract company
            company_elem = card.select_one(selectors['company'])
            company = company_elem.get_text(strip=True) if company_elem else "N/A"
            
            # Extract location
            location_elem = card.select_one(selectors['location'])
            location = location_elem.get_text(strip=True) if location_elem else "N/A"
            
            # Extract URL
            url_elem = card.select_one(selectors['url'])
            url = url_elem.get('href') if url_elem else "N/A"
            
            # Make URL absolute if it's relative
            if url != "N/A" and not url.startswith('http'):
                if platform == 'linkedin':
                    url = f"https://www.linkedin.com{url}"
                elif platform == 'indeed':
                    url = f"https://www.indeed.com{url}"
                elif platform == 'glassdoor':
                    url = f"https://www.glassdoor.com{url}"
                elif platform == 'ziprecruiter':
                    url = f"https://www.ziprecruiter.com{url}"
                elif platform == 'monster':
                    url = f"https://www.monster.com{url}"
            
            # Extract posted date if available
            date_elem = card.select_one(selectors.get('posted_date', ''))
            posted_date = date_elem.get_text(strip=True) if date_elem else "N/A"
            
            return {
                'title': title,
                'company': company,
                'location': location,
                'url': url,
                'platform': platform,
                'posted_date': posted_date,
                'scraped_at': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.debug(f"Error extracting job info: {e}")
            return None
    
    def scrape_all_platforms(self, search_params: Dict) -> Dict[str, List[Dict[str, str]]]:
        """
        Scrape jobs from all supported platforms.
        
        Args:
            search_params (Dict): Search parameters to use across all platforms
            
        Returns:
            Dict[str, List[Dict[str, str]]]: Dictionary with platform names as keys and job listings as values
        """
        all_jobs = {}
        
        logger.info("Starting multi-platform job scraping...")
        
        for platform in self.platforms.keys():
            try:
                platform_jobs = self.scrape_platform(platform, search_params)
                all_jobs[platform] = platform_jobs
                
                # Add delay between platforms
                self._add_delay()
                
            except Exception as e:
                logger.error(f"Failed to scrape {platform}: {e}")
                all_jobs[platform] = []
        
        return all_jobs
    
    def save_results(self, all_jobs: Dict[str, List[Dict[str, str]]], filename: str = "all_platform_jobs.json"):
        """
        Save all scraped jobs to a JSON file.
        
        Args:
            all_jobs (Dict[str, List[Dict[str, str]]]): All scraped jobs by platform
            filename (str): Output filename
        """
        try:
            # Add metadata
            output_data = {
                'metadata': {
                    'scraped_at': datetime.now().isoformat(),
                    'total_platforms': len(all_jobs),
                    'total_jobs': sum(len(jobs) for jobs in all_jobs.values()),
                    'platforms_scraped': list(all_jobs.keys())
                },
                'jobs_by_platform': all_jobs
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(output_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Results saved to {filename}")
            
        except Exception as e:
            logger.error(f"Error saving results: {e}")
    
    def get_summary_stats(self, all_jobs: Dict[str, List[Dict[str, str]]]) -> Dict[str, int]:
        """
        Get summary statistics for all scraped jobs.
        
        Args:
            all_jobs (Dict[str, List[Dict[str, str]]]): All scraped jobs by platform
            
        Returns:
            Dict[str, int]: Summary statistics
        """
        stats = {
            'total_platforms': len(all_jobs),
            'total_jobs': 0,
            'jobs_by_platform': {}
        }
        
        for platform, jobs in all_jobs.items():
            stats['jobs_by_platform'][platform] = len(jobs)
            stats['total_jobs'] += len(jobs)
        
        return stats


def main():
    """Main function to run the multi-platform job scraper."""
    print("🚀 Multi-Platform Job Application Automation Bot")
    print("=" * 60)
    print("Supported platforms: LinkedIn, Indeed, Glassdoor, ZipRecruiter, Monster")
    print("=" * 60)
    
    # Initialize the scraper
    scraper = MultiPlatformJobScraper()
    
    # Define search parameters
    search_params = {
        'keywords': 'python developer',
        'location': 'United States',
        'remote': True,
        'experience_level': 'entry,mid,senior'
    }
    
    print(f"🔍 Searching for: {search_params['keywords']}")
    print(f"📍 Location: {search_params['location']}")
    print(f"🏠 Remote: {search_params['remote']}")
    print()
    
    # Scrape all platforms
    print("⏳ Starting multi-platform scraping...")
    all_jobs = scraper.scrape_all_platforms(search_params)
    
    # Get summary statistics
    stats = scraper.get_summary_stats(all_jobs)
    
    # Display results
    print("\n📊 Scraping Results Summary:")
    print("-" * 40)
    print(f"Total platforms scraped: {stats['total_platforms']}")
    print(f"Total jobs found: {stats['total_jobs']}")
    print()
    
    for platform, job_count in stats['jobs_by_platform'].items():
        print(f"   {platform.title()}: {job_count} jobs")
    
    # Save results
    scraper.save_results(all_jobs)
    
    # Display sample jobs from each platform
    print("\n📋 Sample Jobs by Platform:")
    print("-" * 40)
    
    for platform, jobs in all_jobs.items():
        if jobs:
            print(f"\n{platform.title()} ({len(jobs)} jobs):")
            for i, job in enumerate(jobs[:3], 1):  # Show first 3 jobs
                print(f"  {i}. {job['title']}")
                print(f"     Company: {job['company']}")
                print(f"     Location: {job['location']}")
                print(f"     URL: {job['url'][:80]}...")
                print()
    
    print("✅ Multi-platform scraping completed!")
    print("💾 Results saved to 'all_platform_jobs.json'")


if __name__ == "__main__":
    main() 