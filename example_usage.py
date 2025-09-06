#!/usr/bin/env python3
"""
Example usage of the Multi-Platform Job Scraper

This script demonstrates various ways to use the job scraper system,
including different search configurations and platform combinations.
"""

from multi_platform_scraper import MultiPlatformJobScraper
from config import SEARCH_CONFIG, PLATFORM_CONFIG
import json
import time


def example_basic_scraping():
    """Example 1: Basic scraping with default settings."""
    print("🔍 Example 1: Basic Scraping")
    print("=" * 40)
    
    scraper = MultiPlatformJobScraper()
    
    # Basic search parameters
    search_params = {
        'keywords': 'python developer',
        'location': 'United States',
        'remote': False
    }
    
    print(f"Searching for: {search_params['keywords']}")
    print(f"Location: {search_params['location']}")
    print(f"Remote: {search_params['remote']}")
    print()
    
    # Scrape all enabled platforms
    all_jobs = scraper.scrape_all_platforms(search_params)
    
    # Display results
    for platform, jobs in all_jobs.items():
        print(f"{platform.title()}: {len(jobs)} jobs found")
    
    # Save results
    scraper.save_results(all_jobs, "example_basic_results.json")
    print(f"\n✅ Results saved to 'example_basic_results.json'")


def example_remote_jobs_only():
    """Example 2: Scraping remote jobs only."""
    print("\n🔍 Example 2: Remote Jobs Only")
    print("=" * 40)
    
    scraper = MultiPlatformJobScraper()
    
    # Focus on remote opportunities
    search_params = {
        'keywords': 'software engineer',
        'location': 'Remote',
        'remote': True,
        'experience_level': 'mid'
    }
    
    print(f"Searching for: {search_params['keywords']}")
    print(f"Location: {search_params['location']}")
    print(f"Experience Level: {search_params['experience_level']}")
    print()
    
    # Scrape specific platforms that are good for remote jobs
    platforms = ['linkedin', 'indeed', 'glassdoor']
    all_jobs = {}
    
    for platform in platforms:
        if platform in PLATFORM_CONFIG and PLATFORM_CONFIG[platform]['enabled']:
            print(f"Scraping {platform.title()}...")
            jobs = scraper.scrape_platform(platform, search_params)
            all_jobs[platform] = jobs
            print(f"Found {len(jobs)} jobs on {platform.title()}")
            time.sleep(2)  # Delay between platforms
    
    # Save results
    scraper.save_results(all_jobs, "example_remote_jobs.json")
    print(f"\n✅ Remote job results saved to 'example_remote_jobs.json'")


def example_multiple_keywords():
    """Example 3: Searching with multiple keywords."""
    print("\n🔍 Example 3: Multiple Keywords Search")
    print("=" * 40)
    
    scraper = MultiPlatformJobScraper()
    
    # Multiple search terms
    keywords_list = [
        'python developer',
        'full stack developer',
        'backend engineer',
        'data scientist'
    ]
    
    all_jobs = {}
    
    for keywords in keywords_list:
        print(f"\nSearching for: {keywords}")
        
        search_params = {
            'keywords': keywords,
            'location': 'San Francisco, CA',
            'remote': False
        }
        
        # Scrape LinkedIn for this keyword
        jobs = scraper.scrape_platform('linkedin', search_params)
        all_jobs[keywords] = jobs
        
        print(f"Found {len(jobs)} jobs for '{keywords}'")
        time.sleep(3)  # Delay between searches
    
    # Save results
    scraper.save_results(all_jobs, "example_multiple_keywords.json")
    print(f"\n✅ Multiple keyword results saved to 'example_multiple_keywords.json'")


def example_custom_filters():
    """Example 4: Using custom filters and exclusions."""
    print("\n🔍 Example 4: Custom Filters")
    print("=" * 40)
    
    scraper = MultiPlatformJobScraper()
    
    # Custom search with filters
    search_params = {
        'keywords': 'python developer',
        'location': 'United States',
        'remote': True,
        'experience_level': 'entry',
        'exclude_senior': True,
        'min_salary': 60000
    }
    
    print("Search Configuration:")
    print(f"  Keywords: {search_params['keywords']}")
    print(f"  Location: {search_params['location']}")
    print(f"  Remote Only: {search_params['remote']}")
    print(f"  Experience Level: {search_params['experience_level']}")
    print(f"  Exclude Senior: {search_params['exclude_senior']}")
    print(f"  Min Salary: ${search_params['min_salary']:,}")
    print()
    
    # Scrape Indeed and Glassdoor (good for entry-level positions)
    platforms = ['indeed', 'glassdoor']
    all_jobs = {}
    
    for platform in platforms:
        if platform in PLATFORM_CONFIG and PLATFORM_CONFIG[platform]['enabled']:
            print(f"Scraping {platform.title()}...")
            jobs = scraper.scrape_platform(platform, search_params)
            
            # Apply custom filtering (example)
            filtered_jobs = []
            for job in jobs:
                # Simple filter example - you can implement more sophisticated filtering
                if 'senior' not in job['title'].lower():
                    filtered_jobs.append(job)
            
            all_jobs[platform] = filtered_jobs
            print(f"Found {len(filtered_jobs)} filtered jobs on {platform.title()}")
            time.sleep(2)
    
    # Save results
    scraper.save_results(all_jobs, "example_custom_filters.json")
    print(f"\n✅ Custom filtered results saved to 'example_custom_filters.json'")


def example_data_analysis():
    """Example 5: Basic data analysis of scraped jobs."""
    print("\n🔍 Example 5: Data Analysis")
    print("=" * 40)
    
    # Load previously scraped results
    try:
        with open('example_basic_results.json', 'r') as f:
            data = json.load(f)
        
        all_jobs = data['jobs_by_platform']
        
        print("📊 Job Data Analysis:")
        print("-" * 30)
        
        # Total jobs across all platforms
        total_jobs = sum(len(jobs) for jobs in all_jobs.values())
        print(f"Total Jobs Found: {total_jobs}")
        
        # Jobs per platform
        print("\nJobs per Platform:")
        for platform, jobs in all_jobs.items():
            print(f"  {platform.title()}: {len(jobs)}")
        
        # Company analysis
        companies = {}
        for platform_jobs in all_jobs.values():
            for job in platform_jobs:
                company = job.get('company', 'Unknown')
                companies[company] = companies.get(company, 0) + 1
        
        # Top companies
        top_companies = sorted(companies.items(), key=lambda x: x[1], reverse=True)[:5]
        print(f"\nTop Companies (by job count):")
        for company, count in top_companies:
            print(f"  {company}: {count} jobs")
        
        # Location analysis
        locations = {}
        for platform_jobs in all_jobs.values():
            for job in platform_jobs:
                location = job.get('location', 'Unknown')
                locations[location] = locations.get(location, 0) + 1
        
        # Top locations
        top_locations = sorted(locations.items(), key=lambda x: x[1], reverse=True)[:5]
        print(f"\nTop Locations (by job count):")
        for location, count in top_locations:
            print(f"  {location}: {count} jobs")
        
    except FileNotFoundError:
        print("❌ No previous results found. Run Example 1 first.")


def example_scheduled_scraping():
    """Example 6: Simulating scheduled scraping."""
    print("\n🔍 Example 6: Scheduled Scraping Simulation")
    print("=" * 40)
    
    scraper = MultiPlatformJobScraper()
    
    # Simulate checking for new jobs every hour
    search_params = {
        'keywords': 'python developer',
        'location': 'United States',
        'remote': True
    }
    
    print("Simulating scheduled job checking...")
    print("This would typically run every hour via cron job or scheduler")
    print()
    
    # Scrape for new jobs
    all_jobs = scraper.scrape_all_platforms(search_params)
    
    # Check for new jobs (compare with previous results)
    # In a real implementation, you'd compare with stored results
    total_new_jobs = sum(len(jobs) for jobs in all_jobs.values())
    
    print(f"Found {total_new_jobs} potential new jobs")
    
    if total_new_jobs > 0:
        print("📧 Would send email notification with new job details")
        print("🔔 Would send Slack/Discord notification")
        print("💾 Would update job database")
    
    # Save with timestamp for tracking
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"scheduled_check_{timestamp}.json"
    scraper.save_results(all_jobs, filename)
    print(f"\n✅ Scheduled check results saved to '{filename}'")


def main():
    """Run all examples."""
    print("🚀 Multi-Platform Job Scraper - Examples")
    print("=" * 60)
    print("This script demonstrates various usage patterns for the job scraper.")
    print("Each example will run independently and save results to separate files.")
    print()
    
    try:
        # Run examples
        example_basic_scraping()
        time.sleep(2)
        
        example_remote_jobs_only()
        time.sleep(2)
        
        example_multiple_keywords()
        time.sleep(2)
        
        example_custom_filters()
        time.sleep(2)
        
        example_data_analysis()
        time.sleep(2)
        
        example_scheduled_scraping()
        
        print("\n" + "=" * 60)
        print("✅ All examples completed successfully!")
        print("📁 Check the generated JSON files for results")
        print("🔧 Modify the examples to suit your specific needs")
        
    except KeyboardInterrupt:
        print("\n⚠️  Examples interrupted by user")
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")


if __name__ == "__main__":
    main() 