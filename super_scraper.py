#!/usr/bin/env python3
"""
Super Job Scraper - Multiple Job Platforms

Covers major job platforms for maximum job coverage.
"""

import requests
from bs4 import BeautifulSoup
import time
import json
from datetime import datetime
import random

class SuperJobScraper:
    """Scrapes jobs from multiple platforms."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
        
        # Platform configurations
        self.platforms = {
            'linkedin': {
                'name': 'LinkedIn Jobs',
                'base_url': 'https://www.linkedin.com/jobs/search/',
                'enabled': True,
                'max_pages': 5
            },
            'indeed': {
                'name': 'Indeed',
                'base_url': 'https://www.indeed.com/jobs',
                'enabled': True,
                'max_pages': 5
            },
            'glassdoor': {
                'name': 'Glassdoor',
                'base_url': 'https://www.glassdoor.com/Job/',
                'enabled': True,
                'max_pages': 3
            },
            'ziprecruiter': {
                'name': 'ZipRecruiter',
                'base_url': 'https://www.ziprecruiter.com/candidate/search',
                'enabled': True,
                'max_pages': 3
            },
            'monster': {
                'name': 'Monster',
                'base_url': 'https://www.monster.com/jobs/search/',
                'enabled': True,
                'max_pages': 3
            },
            'careerbuilder': {
                'name': 'CareerBuilder',
                'base_url': 'https://www.careerbuilder.com/jobs',
                'enabled': True,
                'max_pages': 3
            },
            'simplyhired': {
                'name': 'SimplyHired',
                'base_url': 'https://www.simplyhired.com/search',
                'enabled': True,
                'max_pages': 3
            },
            'remoteok': {
                'name': 'RemoteOK',
                'base_url': 'https://remoteok.com',
                'enabled': True,
                'max_pages': 3
            },
            'weworkremotely': {
                'name': 'We Work Remotely',
                'base_url': 'https://weworkremotely.com',
                'enabled': True,
                'max_pages': 3
            },
            'upwork': {
                'name': 'Upwork',
                'base_url': 'https://www.upwork.com/search/jobs',
                'enabled': True,
                'max_pages': 2
            }
        }
    
    def scrape_platform(self, platform: str, keywords: str, location: str):
        """Scrape jobs from a specific platform."""
        if platform not in self.platforms:
            return []
        
        config = self.platforms[platform]
        if not config['enabled']:
            return []
        
        print(f"Scraping {config['name']}...")
        
        jobs = []
        try:
            # Build search URL
            search_url = f"{config['base_url']}?q={keywords.replace(' ', '+')}&l={location.replace(' ', '+')}"
            
            # Fetch and parse
            response = self.session.get(search_url, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract jobs (simplified extraction)
                job_elements = soup.find_all(['div', 'li'], class_=lambda x: x and any(word in x.lower() for word in ['job', 'listing', 'card', 'item']))
                
                for job_elem in job_elements[:20]:  # Limit to 20 jobs per platform
                    try:
                        # Try to extract basic info
                        title_elem = job_elem.find(['h1', 'h2', 'h3', 'h4'])
                        company_elem = job_elem.find(['span', 'div'], class_=lambda x: x and any(word in x.lower() for word in ['company', 'employer']))
                        location_elem = job_elem.find(['span', 'div'], class_=lambda x: x and any(word in x.lower() for word in ['location', 'city']))
                        link_elem = job_elem.find('a')
                        
                        if title_elem:
                            job = {
                                'title': title_elem.get_text(strip=True),
                                'company': company_elem.get_text(strip=True) if company_elem else 'N/A',
                                'location': location_elem.get_text(strip=True) if location_elem else 'N/A',
                                'url': link_elem.get('href') if link_elem else 'N/A',
                                'platform': platform,
                                'scraped_at': datetime.now().isoformat()
                            }
                            jobs.append(job)
                    except:
                        continue
                
                print(f"  Found {len(jobs)} jobs")
            elif response.status_code == 403:
                print(f"  Rate limited (403) - waiting before retry...")
                time.sleep(random.uniform(5, 10))  # Wait longer for rate limits
                # Try one more time
                try:
                    time.sleep(2)
                    response = self.session.get(search_url, timeout=10)
                    if response.status_code == 200:
                        print(f"  Retry successful, found jobs")
                        # Process jobs as above
                        soup = BeautifulSoup(response.content, 'html.parser')
                        job_elements = soup.find_all(['div', 'li'], class_=lambda x: x and any(word in x.lower() for word in ['job', 'listing', 'card', 'item']))
                        
                        for job_elem in job_elements[:10]:  # Reduced limit for retry
                            try:
                                title_elem = job_elem.find(['h1', 'h2', 'h3', 'h4'])
                                company_elem = job_elem.find(['span', 'div'], class_=lambda x: x and any(word in x.lower() for word in ['company', 'employer']))
                                location_elem = job_elem.find(['span', 'div'], class_=lambda x: x and any(word in x.lower() for word in ['location', 'city']))
                                link_elem = job_elem.find('a')
                                
                                if title_elem:
                                    job = {
                                        'title': title_elem.get_text(strip=True),
                                        'company': company_elem.get_text(strip=True) if company_elem else 'N/A',
                                        'location': location_elem.get_text(strip=True) if location_elem else 'N/A',
                                        'url': link_elem.get('href') if link_elem else 'N/A',
                                        'platform': platform,
                                        'scraped_at': datetime.now().isoformat()
                                    }
                                    jobs.append(job)
                            except:
                                continue
                        
                        print(f"  Found {len(jobs)} jobs after retry")
                    else:
                        print(f"  Retry failed: {response.status_code}")
                except Exception as e:
                    print(f"  Retry error: {e}")
            elif response.status_code == 410:
                print(f"  Service unavailable (410) - skipping this platform")
            else:
                print(f"  Failed to fetch: {response.status_code}")
                
        except Exception as e:
            print(f"  Error: {e}")
        
        return jobs
    
    def scrape_all_platforms(self, keywords: str, location: str):
        """Scrape jobs from all enabled platforms."""
        all_jobs = {}
        
        print(f"🚀 Starting super job scraping...")
        print(f"🔍 Keywords: {keywords}")
        print(f"📍 Location: {location}")
        print(f"🌐 Platforms: {len([p for p, config in self.platforms.items() if config['enabled']])}")
        print()
        
        for platform in self.platforms:
            jobs = self.scrape_platform(platform, keywords, location)
            all_jobs[platform] = jobs
            
            # Add delay between platforms
            time.sleep(random.uniform(2, 5))
        
        return all_jobs
    
    def save_results(self, all_jobs, filename="super_job_results.json"):
        """Save results to JSON file."""
        output_data = {
            'metadata': {
                'scraped_at': datetime.now().isoformat(),
                'total_platforms': len(all_jobs),
                'total_jobs': sum(len(jobs) for jobs in all_jobs.values())
            },
            'jobs_by_platform': all_jobs
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Results saved to {filename}")

def main():
    print("🚀 Super Job Scraper - Multiple Platforms")
    print("=" * 50)
    
    scraper = SuperJobScraper()
    
    keywords = input("Enter job keywords (e.g., 'python developer'): ").strip() or "python developer"
    location = input("Enter location (e.g., 'United States'): ").strip() or "United States"
    
    print()
    
    # Scrape all platforms
    all_jobs = scraper.scrape_all_platforms(keywords, location)
    
    # Show summary
    total_jobs = sum(len(jobs) for jobs in all_jobs.values())
    print(f"\n📊 Total jobs found: {total_jobs}")
    
    for platform, jobs in all_jobs.items():
        print(f"   {platform.title()}: {len(jobs)} jobs")
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"super_job_results_{timestamp}.json"
    scraper.save_results(all_jobs, filename)
    
    print(f"\n✅ Super job scraping completed!")

if __name__ == "__main__":
    main() 