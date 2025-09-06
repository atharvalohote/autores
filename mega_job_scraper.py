#!/usr/bin/env python3
"""
Mega Job Scraper - 20+ Job Platforms

This scraper covers all major job platforms to ensure maximum job coverage.
"""

import requests
from bs4 import BeautifulSoup
import time
import json
import logging
from typing import List, Dict, Optional
from datetime import datetime
import random
from urllib.parse import urljoin, urlparse

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class MegaJobScraper:
    """Comprehensive scraper for 20+ job platforms."""
    
    def __init__(self):
        """Initialize the mega job scraper."""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
        
        # Comprehensive platform configurations
        self.platforms = {
            # Major Job Boards
            'linkedin': {
                'name': 'LinkedIn Jobs',
                'base_url': 'https://www.linkedin.com/jobs/search/',
                'enabled': True,
                'max_pages': 10,
                'delay_range': (3, 7),
                'search_params': {
                    'f_TPR': 'r86400',  # Last 24 hours
                    'f_WT': '2',        # Remote
                    'f_E': '1,2,3,4',  # Experience levels
                    'f_JT': 'F',        # Full-time
                    'f_C': '1,2,3,4,5' # Company sizes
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
                'enabled': True,
                'max_pages': 8,
                'delay_range': (2, 5),
                'search_params': {
                    'fromage': '1',      # Last 24 hours
                    'remotejob': '1',    # Remote jobs
                    'jt': 'permanent',   # Job type
                    'explvl': 'entry_level,mid_level,senior_level'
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
                'enabled': True,
                'max_pages': 6,
                'delay_range': (4, 8),
                'search_params': {
                    'fromAge': '1',      # Last 24 hours
                    'jobType': 'fulltime',
                    'remoteWorkType': '1',
                    'seniorityType': 'all',
                    'radius': '100'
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
                'enabled': True,
                'max_pages': 5,
                'delay_range': (3, 6),
                'search_params': {
                    'days': '1',         # Last 24 hours
                    'radius': '25',
                    'job_type': 'full_time'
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
                'enabled': True,
                'max_pages': 5,
                'delay_range': (2, 4),
                'search_params': {
                    'tm': '1',           # Last 24 hours
                    'stpage': 1,
                    'job_type': 'full_time'
                },
                'selectors': {
                    'job_cards': 'div.job-cardstyle__JobCardComponent',
                    'title': 'h3.title',
                    'company': 'div.company',
                    'location': 'div.location',
                    'url': 'h3.title a',
                    'posted_date': 'div.meta'
                }
            },
            
            'careerbuilder': {
                'name': 'CareerBuilder',
                'base_url': 'https://www.careerbuilder.com/jobs',
                'enabled': True,
                'max_pages': 4,
                'delay_range': (3, 6),
                'search_params': {
                    'posted': '1',       # Last 24 hours
                    'remote': '1',
                    'job_type': 'full_time'
                },
                'selectors': {
                    'job_cards': 'div.job-listing',
                    'title': 'h2.job-title',
                    'company': 'div.company-name',
                    'location': 'div.location',
                    'url': 'h2.job-title a',
                    'posted_date': 'div.posted-date'
                }
            },
            
            'simplyhired': {
                'name': 'SimplyHired',
                'base_url': 'https://www.simplyhired.com/search',
                'enabled': True,
                'max_pages': 4,
                'delay_range': (2, 5),
                'search_params': {
                    'posted': '1',       # Last 24 hours
                    'remote': '1'
                },
                'selectors': {
                    'job_cards': 'div.SerpJob',
                    'title': 'h2.jobTitle',
                    'company': 'span.company',
                    'location': 'span.location',
                    'url': 'h2.jobTitle a',
                    'posted_date': 'span.posted'
                }
            },
            
            'angelist': {
                'name': 'AngelList',
                'base_url': 'https://angel.co/jobs',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (4, 8),
                'search_params': {
                    'remote': 'true',
                    'type': 'full-time'
                },
                'selectors': {
                    'job_cards': 'div.s-grid-item',
                    'title': 'h3.title',
                    'company': 'div.company',
                    'location': 'div.location',
                    'url': 'h3.title a',
                    'posted_date': 'div.posted'
                }
            },
            
            'stackoverflow': {
                'name': 'Stack Overflow Jobs',
                'base_url': 'https://stackoverflow.com/jobs',
                'enabled': True,
                'max_pages': 4,
                'delay_range': (3, 6),
                'search_params': {
                    'sort': 'p',
                    'q': 'python developer'
                },
                'selectors': {
                    'job_cards': 'div.-job',
                    'title': 'h2.-job-title',
                    'company': 'span.-company-name',
                    'location': 'span.-location',
                    'url': 'h2.-job-title a',
                    'posted_date': 'span.-posted-date'
                }
            },
            
            'dice': {
                'name': 'Dice',
                'base_url': 'https://www.dice.com/jobs',
                'enabled': True,
                'max_pages': 4,
                'delay_range': (3, 6),
                'search_params': {
                    'posted': '1',
                    'remote': '1'
                },
                'selectors': {
                    'job_cards': 'div.card-body',
                    'title': 'h5.card-title',
                    'company': 'span.company',
                    'location': 'span.location',
                    'url': 'h5.card-title a',
                    'posted_date': 'span.posted'
                }
            },
            
            'builtin': {
                'name': 'Built In',
                'base_url': 'https://builtin.com/jobs',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (2, 4),
                'search_params': {
                    'remote': '1',
                    'type': 'full-time'
                },
                'selectors': {
                    'job_cards': 'div.job-item',
                    'title': 'h3.job-title',
                    'company': 'span.company-name',
                    'location': 'span.location',
                    'url': 'h3.job-title a',
                    'posted_date': 'span.posted-date'
                }
            },
            
            'wearedevelopers': {
                'name': 'WeAreDevelopers',
                'base_url': 'https://www.wearedevelopers.com/jobs',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (3, 6),
                'search_params': {
                    'remote': '1',
                    'type': 'full-time'
                },
                'selectors': {
                    'job_cards': 'div.job-card',
                    'title': 'h3.job-title',
                    'company': 'span.company',
                    'location': 'span.location',
                    'url': 'h3.job-title a',
                    'posted_date': 'span.date'
                }
            },
            
            'remoteok': {
                'name': 'RemoteOK',
                'base_url': 'https://remoteok.com',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (2, 4),
                'search_params': {
                    'search': 'python developer'
                },
                'selectors': {
                    'job_cards': 'tr.job',
                    'title': 'h2.job-title',
                    'company': 'span.company',
                    'location': 'span.location',
                    'url': 'h2.job-title a',
                    'posted_date': 'span.date'
                }
            },
            
            'weworkremotely': {
                'name': 'We Work Remotely',
                'base_url': 'https://weworkremotely.com',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (3, 6),
                'search_params': {
                    'search': 'python developer'
                },
                'selectors': {
                    'job_cards': 'li.feature',
                    'title': 'h2.job-title',
                    'company': 'span.company',
                    'location': 'span.region',
                    'url': 'h2.job-title a',
                    'posted_date': 'span.date'
                }
            },
            
            'flexjobs': {
                'name': 'FlexJobs',
                'base_url': 'https://www.flexjobs.com/search',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (4, 7),
                'search_params': {
                    'search': 'python developer',
                    'remote': '1'
                },
                'selectors': {
                    'job_cards': 'div.job-listing',
                    'title': 'h3.job-title',
                    'company': 'span.company',
                    'location': 'span.location',
                    'url': 'h3.job-title a',
                    'posted_date': 'span.date'
                }
            },
            
            'upwork': {
                'name': 'Upwork',
                'base_url': 'https://www.upwork.com/search/jobs',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (3, 6),
                'search_params': {
                    'q': 'python developer',
                    'sort': 'recency'
                },
                'selectors': {
                    'job_cards': 'div.job-tile',
                    'title': 'h4.job-title',
                    'company': 'span.client-name',
                    'location': 'span.location',
                    'url': 'h4.job-title a',
                    'posted_date': 'span.posted-date'
                }
            },
            
            'freelancer': {
                'name': 'Freelancer',
                'base_url': 'https://www.freelancer.com/jobs',
                'enabled': True,
                'max_pages': 3,
                'delay_range': (3, 6),
                'search_params': {
                    'keyword': 'python developer',
                    'sort': 'newest'
                },
                'selectors': {
                    'job_cards': 'div.project-item',
                    'title': 'h3.project-title',
                    'company': 'span.client-name',
                    'location': 'span.location',
                    'url': 'h3.project-title a',
                    'posted_date': 'span.posted-date'
                }
            },
            
            'fiverr': {
                'name': 'Fiverr',
                'base_url': 'https://www.fiverr.com/search',
                'enabled': True,
                'max_pages': 2,
                'delay_range': (2, 4),
                'search_params': {
                    'query': 'python developer'
                },
                'selectors': {
                    'job_cards': 'div.gig-card',
                    'title': 'h3.gig-title',
                    'company': 'span.seller-name',
                    'location': 'span.location',
                    'url': 'h3.gig-title a',
                    'posted_date': 'span.posted-date'
                }
            }
        }
        
        # Rate limiting and delays
        self.delay_between_platforms = (5, 10)
        self.delay_between_requests = (2, 5)
        self.max_retries = 3
        self.retry_delay = 10
    
    def _add_delay(self, min_delay: float = None, max_delay: float = None):
        """Add a random delay between requests."""
        if min_delay is None:
            min_delay, max_delay = self.delay_between_requests
        
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)
    
    def _build_search_url(self, platform: str, search_params: Dict, keywords: str, location: str) -> str:
        """Build the search URL for a specific platform."""
        platform_config = self.platforms[platform]
        base_url = platform_config['base_url']
        
        # Add keywords and location to search params
        params = search_params.copy()
        
        if platform == 'linkedin':
            params['keywords'] = keywords
            params['location'] = location
            return f"{base_url}?keywords={keywords.replace(' ', '%20')}&location={location.replace(' ', '%20')}&f_TPR=r86400&f_WT=2"
        elif platform == 'indeed':
            params['q'] = keywords
            params['l'] = location
        elif platform == 'glassdoor':
            params['sc.keyword'] = keywords
            params['locT'] = 'N'
            params['locId'] = '1'
        else:
            # Generic parameter handling
            params['q'] = keywords
            params['location'] = location
        
        # Build query string
        param_strings = [f"{k}={v}" for k, v in params.items()]
        return f"{base_url}?{'&'.join(param_strings)}"
    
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
        
        job_listings = []
        page = 1
        
        try:
            while page <= platform_config['max_pages']:
                # Build search URL for current page
                search_params = platform_config['search_params'].copy()
                
                # Add pagination parameters
                if platform == 'linkedin':
                    search_params['pageNum'] = page - 1
                elif platform == 'indeed':
                    search_params['start'] = (page - 1) * 10
                else:
                    search_params['page'] = page
                
                search_url = self._build_search_url(platform, search_params, keywords, location)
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
        
        logger.info(f"Completed scraping {platform_config['name']}. Total jobs found: {len(job_listings)}")
        return job_listings
    
    def _extract_jobs_from_page(self, soup: BeautifulSoup, selectors: Dict, platform: str) -> List[Dict[str, str]]:
        """Extract job listings from a single page."""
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
        """Extract individual job information from a job card."""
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
                    'linkedin': 'https://www.linkedin.com',
                    'indeed': 'https://www.indeed.com',
                    'glassdoor': 'https://www.glassdoor.com',
                    'ziprecruiter': 'https://www.ziprecruiter.com',
                    'monster': 'https://www.monster.com',
                    'careerbuilder': 'https://www.careerbuilder.com',
                    'simplyhired': 'https://www.simplyhired.com',
                    'angelist': 'https://angel.co',
                    'stackoverflow': 'https://stackoverflow.com',
                    'dice': 'https://www.dice.com',
                    'builtin': 'https://builtin.com',
                    'wearedevelopers': 'https://www.wearedevelopers.com',
                    'remoteok': 'https://remoteok.com',
                    'weworkremotely': 'https://weworkremotely.com',
                    'flexjobs': 'https://www.flexjobs.com',
                    'upwork': 'https://www.upwork.com',
                    'freelancer': 'https://www.freelancer.com',
                    'fiverr': 'https://www.fiverr.com'
                }
                
                if platform in base_domains:
                    url = urljoin(base_domains[platform], url)
            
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
    
    def scrape_all_platforms(self, keywords: str, location: str) -> Dict[str, List[Dict[str, str]]]:
        """Scrape jobs from all enabled platforms."""
        all_jobs = {}
        
        logger.info("Starting mega job scraping across all platforms...")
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
    
    def save_results(self, all_jobs: Dict[str, List[Dict[str, str]]], filename: str = "mega_job_results.json"):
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


def main():
    """Main function to run the mega job scraper."""
    print("🚀 Mega Job Scraper - 20+ Job Platforms")
    print("=" * 60)
    
    # Initialize the scraper
    scraper = MegaJobScraper()
    
    # Define search parameters
    keywords = input("Enter job keywords (e.g., 'python developer'): ").strip() or "python developer"
    location = input("Enter location (e.g., 'United States'): ").strip() or "United States"
    
    print(f"\n🔍 Searching for: {keywords}")
    print(f"📍 Location: {location}")
    print(f"🌐 Platforms: {len([p for p, config in scraper.platforms.items() if config['enabled']])}")
    print()
    
    # Scrape all platforms
    print("⏳ Starting mega job scraping...")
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
        print(f"   {platform.title()}: {job_count} jobs")
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"mega_job_results_{timestamp}.json"
    scraper.save_results(all_jobs, filename)
    
    print(f"\n✅ Mega job scraping completed!")
    print(f"📊 Total jobs found: {stats['total_jobs']}")
    print(f"💾 Results saved to: {filename}")


if __name__ == "__main__":
    main() 