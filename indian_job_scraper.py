#!/usr/bin/env python3
"""
Indian Job Scraper - Comprehensive Job Search for Indian Market

This scraper targets major Indian job platforms with working selectors and anti-detection measures.
"""

import requests
from bs4 import BeautifulSoup
import time
import json
import logging
from typing import List, Dict, Optional
from datetime import datetime
import random
from urllib.parse import urljoin, urlparse, quote
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class IndianJobScraper:
    """Comprehensive scraper for Indian job platforms."""
    
    def __init__(self, use_selenium=True):
        """Initialize the Indian job scraper."""
        self.use_selenium = use_selenium
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
        
        # Rate limiting and delays
        self.delay_between_platforms = (5, 10)
        self.delay_between_requests = (2, 5)
        self.max_retries = 3
        self.retry_delay = 10
        
        # Initialize Selenium if needed
        self.driver = None
        if self.use_selenium:
            self._setup_selenium()
        
        # Indian job platforms with working configurations
        self.platforms = {
            'naukri': {
                'name': 'Naukri.com',
                'base_url': 'https://www.naukri.com',
                'enabled': True,
                'max_pages': 5,
                'delay_range': (3, 6),
                'search_url': 'https://www.naukri.com/jobs-in-{location}',
                'search_params': {
                    'k': '{keywords}',
                    'experience': '0-2',
                    'jobType': 'permanent',
                    'workMode': 'workFromOffice,workFromHome'
                },
                'selectors': {
                    'job_cards': 'article.jobTuple',
                    'title': 'a.title',
                    'company': 'a.subTitle',
                    'location': 'span.location',
                    'experience': 'span.experience',
                    'salary': 'span.salary',
                    'url': 'a.title',
                    'posted_date': 'span.postedDate'
                }
            },
            
            'indeed_india': {
                'name': 'Indeed India',
                'base_url': 'https://in.indeed.com',
                'enabled': True,
                'max_pages': 5,
                'delay_range': (4, 7),
                'search_url': 'https://in.indeed.com/jobs',
                'search_params': {
                    'q': '{keywords}',
                    'l': '{location}',
                    'fromage': '1',
                    'remotejob': '1',
                    'jt': 'permanent'
                },
                'selectors': {
                    'job_cards': 'div.job_seen_beacon',
                    'title': 'h2.jobTitle span[title]',
                    'company': 'span[data-testid="company-name"]',
                    'location': 'div[data-testid="text-location"]',
                    'salary': 'div[data-testid="attribute_snippet_testid"]',
                    'url': 'h2.jobTitle a',
                    'posted_date': 'span[data-testid="job-age"]'
                }
            },
            
            'monster_india': {
                'name': 'Monster India',
                'base_url': 'https://www.monsterindia.com',
                'enabled': True,
                'max_pages': 4,
                'delay_range': (3, 6),
                'search_url': 'https://www.monsterindia.com/search/{keywords}-jobs-in-{location}',
                'search_params': {
                    'search': '{keywords}',
                    'locations': '{location}',
                    'experience': '0-2',
                    'job_type': 'permanent'
                },
                'selectors': {
                    'job_cards': 'div.job-cardstyle__JobCardComponent',
                    'title': 'h3.title',
                    'company': 'div.company',
                    'location': 'div.location',
                    'experience': 'div.experience',
                    'salary': 'div.salary',
                    'url': 'h3.title a',
                    'posted_date': 'div.meta'
                }
            },
            
            'timesjobs': {
                'name': 'TimesJobs',
                'base_url': 'https://www.timesjobs.com',
                'enabled': True,
                'max_pages': 4,
                'delay_range': (3, 6),
                'search_url': 'https://www.timesjobs.com/candidate/job-search.html',
                'search_params': {
                    'searchType': 'personalizedSearch',
                    'from': 'submit',
                    'txtKeywords': '{keywords}',
                    'txtLocation': '{location}',
                    'cboWorkExp1': '0',
                    'cboWorkExp2': '2'
                },
                'selectors': {
                    'job_cards': 'li.clearfix.job-bx.wht-shd-bx',
                    'title': 'h2 a',
                    'company': 'h3 a',
                    'location': 'span.loc',
                    'experience': 'ul.top-joblist li:nth-child(2)',
                    'salary': 'ul.top-joblist li:nth-child(3)',
                    'url': 'h2 a',
                    'posted_date': 'span.sim-posted'
                }
            },
            
            'shine': {
                'name': 'Shine.com',
                'base_url': 'https://www.shine.com',
                'enabled': True,
                'max_pages': 4,
                'delay_range': (3, 6),
                'search_url': 'https://www.shine.com/job-search/{keywords}-jobs-in-{location}',
                'search_params': {
                    'q': '{keywords}',
                    'loc': '{location}',
                    'exp': '0-2',
                    'type': 'permanent'
                },
                'selectors': {
                    'job_cards': 'div.jobCard',
                    'title': 'h3.jobTitle',
                    'company': 'div.companyName',
                    'location': 'div.location',
                    'experience': 'div.experience',
                    'salary': 'div.salary',
                    'url': 'h3.jobTitle a',
                    'posted_date': 'div.postedDate'
                }
            },
            
            'linkedin_india': {
                'name': 'LinkedIn India',
                'base_url': 'https://www.linkedin.com',
                'enabled': True,
                'max_pages': 5,
                'delay_range': (5, 8),
                'search_url': 'https://www.linkedin.com/jobs/search/',
                'search_params': {
                    'keywords': '{keywords}',
                    'location': '{location}',
                    'f_TPR': 'r86400',
                    'f_WT': '2',
                    'f_E': '1,2',
                    'f_JT': 'F'
                },
                'selectors': {
                    'job_cards': 'div.base-card',
                    'title': 'h3.base-search-card__title',
                    'company': 'h4.base-search-card__subtitle',
                    'location': 'span.job-search-card__location',
                    'url': 'a.base-card__full-link',
                    'posted_date': 'time.job-search-card__listdate'
                }
            }
        }
    
    def _setup_selenium(self):
        """Setup Selenium WebDriver with anti-detection measures."""
        try:
            chrome_options = Options()
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--disable-blink-features=AutomationControlled')
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            chrome_options.add_argument('--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
            
            # Try regular Chrome
            try:
                self.driver = webdriver.Chrome(options=chrome_options)
            except:
                logger.warning("Chrome WebDriver not found, falling back to requests-only mode")
                self.use_selenium = False
                return
            
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            logger.info("Selenium WebDriver initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize Selenium: {e}")
            self.use_selenium = False
    
    def _add_delay(self, min_delay: float = None, max_delay: float = None):
        """Add a random delay between requests."""
        if min_delay is None:
            min_delay, max_delay = self.delay_between_requests
        
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)
    
    def _build_search_url(self, platform: str, keywords: str, location: str) -> str:
        """Build the search URL for a specific platform."""
        platform_config = self.platforms[platform]
        
        if platform == 'naukri':
            # Naukri specific URL building
            location_encoded = location.replace(' ', '-').lower()
            keywords_encoded = keywords.replace(' ', '-').lower()
            return f"https://www.naukri.com/{keywords_encoded}-jobs-in-{location_encoded}"
        
        elif platform == 'indeed_india':
            # Indeed India specific
            params = platform_config['search_params'].copy()
            params['q'] = keywords
            params['l'] = location
            param_strings = [f"{k}={quote(str(v))}" for k, v in params.items()]
            return f"{platform_config['search_url']}?{'&'.join(param_strings)}"
        
        elif platform == 'monster_india':
            # Monster India specific
            location_encoded = location.replace(' ', '-').lower()
            keywords_encoded = keywords.replace(' ', '-').lower()
            return f"https://www.monsterindia.com/search/{keywords_encoded}-jobs-in-{location_encoded}"
        
        elif platform == 'timesjobs':
            # TimesJobs specific
            params = platform_config['search_params'].copy()
            params['txtKeywords'] = keywords
            params['txtLocation'] = location
            param_strings = [f"{k}={quote(str(v))}" for k, v in params.items()]
            return f"{platform_config['search_url']}?{'&'.join(param_strings)}"
        
        elif platform == 'shine':
            # Shine specific
            location_encoded = location.replace(' ', '-').lower()
            keywords_encoded = keywords.replace(' ', '-').lower()
            return f"https://www.shine.com/job-search/{keywords_encoded}-jobs-in-{location_encoded}"
        
        else:
            # Generic handling
            params = platform_config['search_params'].copy()
            params['keywords'] = keywords
            params['location'] = location
            param_strings = [f"{k}={quote(str(v))}" for k, v in params.items()]
            return f"{platform_config['search_url']}?{'&'.join(param_strings)}"
    
    def scrape_platform(self, platform: str, keywords: str, location: str) -> List[Dict[str, str]]:
        """Scrape jobs from a specific platform."""
        if platform not in self.platforms:
            logger.error(f"Unsupported platform: {platform}")
            return []
        
        platform_config = self.platforms[platform]
        if not platform_config['enabled']:
            logger.info(f"Platform {platform} is disabled")
            return []
        
        logger.info(f"Starting to scrape {platform_config['name']}")
        
        if self.use_selenium and self.driver:
            return self._scrape_with_selenium(platform, keywords, location)
        else:
            return self._scrape_with_requests(platform, keywords, location)
    
    def _scrape_with_selenium(self, platform: str, keywords: str, location: str) -> List[Dict[str, str]]:
        """Scrape using Selenium for JavaScript-heavy sites."""
        platform_config = self.platforms[platform]
        job_listings = []
        
        try:
            search_url = self._build_search_url(platform, keywords, location)
            logger.info(f"Scraping {platform_config['name']} with Selenium: {search_url}")
            
            self.driver.get(search_url)
            time.sleep(3)  # Wait for page to load
            
            # Scroll to load more content
            for _ in range(3):
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(1)
            
            # Extract jobs from the page
            job_listings = self._extract_jobs_from_selenium_page(platform_config['selectors'], platform)
            
        except Exception as e:
            logger.error(f"Error scraping {platform} with Selenium: {e}")
        
        return job_listings
    
    def _scrape_with_requests(self, platform: str, keywords: str, location: str) -> List[Dict[str, str]]:
        """Scrape using requests for simpler sites."""
        platform_config = self.platforms[platform]
        job_listings = []
        page = 1
        
        try:
            while page <= platform_config['max_pages']:
                search_url = self._build_search_url(platform, keywords, location)
                
                # Add pagination if supported
                if page > 1:
                    if platform == 'naukri':
                        search_url += f"?pageNo={page}"
                    elif platform == 'indeed_india':
                        search_url += f"&start={(page-1)*10}"
                    elif platform == 'monster_india':
                        search_url += f"?page={page}"
                
                logger.info(f"Scraping page {page} from {platform_config['name']}")
                
                # Fetch page content with retries
                for attempt in range(self.max_retries):
                    try:
                        response = self.session.get(search_url, timeout=15)
                        if response.status_code == 200:
                            break
                        elif response.status_code == 429:  # Rate limited
                            logger.warning(f"Rate limited on {platform}, waiting {self.retry_delay} seconds")
                            time.sleep(self.retry_delay)
                            continue
                        else:
                            logger.warning(f"Failed to fetch page {page} from {platform}: {response.status_code}")
                            break
                    except Exception as e:
                        if attempt == self.max_retries - 1:
                            logger.error(f"Failed to fetch page {page} from {platform} after {self.max_retries} attempts: {e}")
                            break
                        time.sleep(self.retry_delay)
                        continue
                else:
                    break  # All retries failed
                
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
                self._add_delay(*platform_config['delay_range'])
                page += 1
                
        except Exception as e:
            logger.error(f"Error scraping {platform}: {e}")
        
        return job_listings
    
    def _extract_jobs_from_selenium_page(self, selectors: Dict, platform: str) -> List[Dict[str, str]]:
        """Extract job listings from a Selenium page."""
        jobs = []
        
        try:
            job_cards = self.driver.find_elements(By.CSS_SELECTOR, selectors['job_cards'])
            
            for card in job_cards[:20]:  # Limit to first 20 jobs per page
                try:
                    job_info = self._extract_job_info_from_element(card, selectors, platform)
                    if job_info:
                        jobs.append(job_info)
                        
                except Exception as e:
                    logger.debug(f"Error extracting job from card: {e}")
                    continue
                    
        except Exception as e:
            logger.error(f"Error extracting jobs from Selenium page: {e}")
        
        return jobs
    
    def _extract_jobs_from_page(self, soup: BeautifulSoup, selectors: Dict, platform: str) -> List[Dict[str, str]]:
        """Extract job listings from a BeautifulSoup page."""
        jobs = []
        
        try:
            job_cards = soup.select(selectors['job_cards'])
            
            for card in job_cards[:20]:  # Limit to first 20 jobs per page
                try:
                    job_info = self._extract_job_info(card, selectors, platform)
                    if job_info:
                        jobs.append(job_info)
                        
                except Exception as e:
                    logger.debug(f"Error extracting job from card: {e}")
                    continue
                    
        except Exception as e:
            logger.error(f"Error extracting jobs from page: {e}")
        
        return jobs
    
    def _extract_job_info_from_element(self, card, selectors: Dict, platform: str) -> Optional[Dict[str, str]]:
        """Extract individual job information from a Selenium element."""
        try:
            # Extract title
            try:
                title_elem = card.find_element(By.CSS_SELECTOR, selectors['title'])
                title = title_elem.text.strip()
            except:
                title = "N/A"
            
            # Extract company
            try:
                company_elem = card.find_element(By.CSS_SELECTOR, selectors['company'])
                company = company_elem.text.strip()
            except:
                company = "N/A"
            
            # Extract location
            try:
                location_elem = card.find_element(By.CSS_SELECTOR, selectors['location'])
                location = location_elem.text.strip()
            except:
                location = "N/A"
            
            # Extract URL
            try:
                url_elem = card.find_element(By.CSS_SELECTOR, selectors['url'])
                url = url_elem.get_attribute('href')
            except:
                url = "N/A"
            
            # Extract experience if available
            try:
                exp_elem = card.find_element(By.CSS_SELECTOR, selectors.get('experience', ''))
                experience = exp_elem.text.strip()
            except:
                experience = "N/A"
            
            # Extract salary if available
            try:
                salary_elem = card.find_element(By.CSS_SELECTOR, selectors.get('salary', ''))
                salary = salary_elem.text.strip()
            except:
                salary = "N/A"
            
            # Extract posted date if available
            try:
                date_elem = card.find_element(By.CSS_SELECTOR, selectors.get('posted_date', ''))
                posted_date = date_elem.text.strip()
            except:
                posted_date = "N/A"
            
            return {
                'title': title,
                'company': company,
                'location': location,
                'experience': experience,
                'salary': salary,
                'url': url,
                'platform': platform,
                'posted_date': posted_date,
                'scraped_at': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.debug(f"Error extracting job info from element: {e}")
            return None
    
    def _extract_job_info(self, card, selectors: Dict, platform: str) -> Optional[Dict[str, str]]:
        """Extract individual job information from a BeautifulSoup element."""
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
                base_domains = {
                    'naukri': 'https://www.naukri.com',
                    'indeed_india': 'https://in.indeed.com',
                    'monster_india': 'https://www.monsterindia.com',
                    'timesjobs': 'https://www.timesjobs.com',
                    'shine': 'https://www.shine.com',
                    'linkedin_india': 'https://www.linkedin.com'
                }
                
                if platform in base_domains:
                    url = urljoin(base_domains[platform], url)
            
            # Extract experience if available
            exp_elem = card.select_one(selectors.get('experience', ''))
            experience = exp_elem.get_text(strip=True) if exp_elem else "N/A"
            
            # Extract salary if available
            salary_elem = card.select_one(selectors.get('salary', ''))
            salary = salary_elem.get_text(strip=True) if salary_elem else "N/A"
            
            # Extract posted date if available
            date_elem = card.select_one(selectors.get('posted_date', ''))
            posted_date = date_elem.get_text(strip=True) if date_elem else "N/A"
            
            return {
                'title': title,
                'company': company,
                'location': location,
                'experience': experience,
                'salary': salary,
                'url': url,
                'platform': platform,
                'posted_date': posted_date,
                'scraped_at': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.debug(f"Error extracting job info: {e}")
            return None
    
    def scrape_all_platforms(self, keywords: str, location: str) -> Dict[str, List[Dict[str, str]]]:
        """Scrape jobs from all enabled platforms."""
        all_jobs = {}
        
        logger.info("Starting Indian job scraping across all platforms...")
        logger.info(f"Searching for: {keywords}")
        logger.info(f"Location: {location}")
        
        enabled_platforms = [p for p, config in self.platforms.items() if config['enabled']]
        logger.info(f"Enabled platforms: {len(enabled_platforms)}")
        
        for platform in enabled_platforms:
            try:
                platform_jobs = self.scrape_platform(platform, keywords, location)
                all_jobs[platform] = platform_jobs
                
                # Add delay between platforms
                self._add_delay(*self.delay_between_platforms)
                
            except Exception as e:
                logger.error(f"Failed to scrape {platform}: {e}")
                all_jobs[platform] = []
        
        return all_jobs
    
    def save_results(self, all_jobs: Dict[str, List[Dict[str, str]]], filename: str = "indian_job_results.json"):
        """Save all scraped jobs to a JSON file."""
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
        """Get summary statistics for all scraped jobs."""
        stats = {
            'total_platforms': len(all_jobs),
            'total_jobs': 0,
            'jobs_by_platform': {}
        }
        
        for platform, jobs in all_jobs.items():
            stats['jobs_by_platform'][platform] = len(jobs)
            stats['total_jobs'] += len(jobs)
        
        return stats
    
    def close(self):
        """Clean up resources."""
        if self.driver:
            self.driver.quit()


def main():
    """Main function to run the Indian job scraper."""
    print("🇮🇳 Indian Job Scraper - Find Jobs in India")
    print("=" * 60)
    
    # Initialize the scraper
    scraper = IndianJobScraper(use_selenium=True)
    
    try:
        # Define search parameters
        keywords = input("Enter job keywords (e.g., 'python developer'): ").strip() or "python developer"
        location = input("Enter location (e.g., 'Pune'): ").strip() or "Pune"
        
        print(f"\n🔍 Searching for: {keywords}")
        print(f"📍 Location: {location}")
        print(f"🌐 Platforms: {len([p for p, config in scraper.platforms.items() if config['enabled']])}")
        print()
        
        # Scrape all platforms
        print("⏳ Starting Indian job scraping...")
        all_jobs = scraper.scrape_all_platforms(keywords, location)
        
        # Get summary statistics
        stats = scraper.get_summary_stats(all_jobs)
        
        # Display results
        print(f"\n📊 Scraping Results Summary:")
        print("-" * 40)
        print(f"Total platforms scraped: {stats['total_platforms']}")
        print(f"Total jobs found: {stats['total_jobs']}")
        print()
        
        for platform, job_count in stats['jobs_by_platform'].items():
            print(f"   {platform.replace('_', ' ').title()}: {job_count} jobs")
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"indian_job_results_{timestamp}.json"
        scraper.save_results(all_jobs, filename)
        
        print(f"\n✅ Indian job scraping completed!")
        print(f"📊 Total jobs found: {stats['total_jobs']}")
        print(f"💾 Results saved to: {filename}")
        
    finally:
        scraper.close()


if __name__ == "__main__":
    main()
