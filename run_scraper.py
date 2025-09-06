#!/usr/bin/env python3
"""
Command-line interface for the Multi-Platform Job Scraper

This script provides an easy way to run the job scraper with different configurations
and options from the command line.
"""

import argparse
import sys
import os
from datetime import datetime
from multi_platform_scraper import MultiPlatformJobScraper
from config import SEARCH_CONFIG, PLATFORM_CONFIG, SCRAPING_CONFIG, OUTPUT_CONFIG
import json


def create_parser():
    """Create and configure the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description='Multi-Platform Job Application Automation Bot',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic scraping with default settings
  python run_scraper.py

  # Scrape specific platforms only
  python run_scraper.py --platforms linkedin indeed

  # Custom search keywords and location
  python run_scraper.py --keywords "python developer" --location "San Francisco"

  # Scrape with custom filters
  python run_scraper.py --exclude-senior --min-salary 80000

  # Save results to specific directory
  python run_scraper.py --output-dir "my_jobs"

  # Run in quiet mode (minimal output)
  python run_scraper.py --quiet

  # Show available platforms
  python run_scraper.py --list-platforms
        """
    )
    
    # Basic options
    parser.add_argument(
        '--keywords',
        type=str,
        default='python developer',
        help='Job search keywords (default: "python developer")'
    )
    
    parser.add_argument(
        '--location',
        type=str,
        default='United States',
        help='Job location (default: "United States")'
    )
    
    parser.add_argument(
        '--platforms',
        nargs='+',
        choices=list(PLATFORM_CONFIG.keys()),
        help='Specific platforms to scrape (default: all enabled platforms)'
    )
    
    # Filtering options
    parser.add_argument(
        '--exclude-senior',
        action='store_true',
        help='Exclude senior-level positions'
    )
    
    parser.add_argument(
        '--min-salary',
        type=int,
        help='Minimum salary requirement (in USD)'
    )
    
    parser.add_argument(
        '--remote-only',
        action='store_true',
        help='Only show remote jobs'
    )
    
    parser.add_argument(
        '--experience-level',
        choices=['entry', 'mid', 'senior', 'all'],
        default='all',
        help='Experience level filter (default: all)'
    )
    
    # Output options
    parser.add_argument(
        '--output-dir',
        type=str,
        default='scraped_jobs',
        help='Output directory for results (default: "scraped_jobs")'
    )
    
    parser.add_argument(
        '--filename',
        type=str,
        help='Custom filename for results (without extension)'
    )
    
    parser.add_argument(
        '--format',
        choices=['json', 'csv', 'both'],
        default='both',
        help='Output format (default: both)'
    )
    
    # Scraping options
    parser.add_argument(
        '--max-pages',
        type=int,
        default=5,
        help='Maximum pages to scrape per platform (default: 5)'
    )
    
    parser.add_argument(
        '--delay',
        type=float,
        default=3.0,
        help='Delay between requests in seconds (default: 3.0)'
    )
    
    # Control options
    parser.add_argument(
        '--quiet',
        action='store_true',
        help='Run in quiet mode with minimal output'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show what would be scraped without actually doing it'
    )
    
    parser.add_argument(
        '--list-platforms',
        action='store_true',
        help='List all available platforms and exit'
    )
    
    parser.add_argument(
        '--config-file',
        type=str,
        help='Path to custom configuration file'
    )
    
    return parser


def list_platforms():
    """Display all available platforms with their status."""
    print("Available Job Platforms:")
    print("=" * 50)
    
    for platform, config in PLATFORM_CONFIG.items():
        status = "✅ Enabled" if config['enabled'] else "❌ Disabled"
        print(f"{platform.title():<15} - {status}")
        print(f"  Base URL: {config['base_url']}")
        print(f"  Max Pages: {config['max_pages']}")
        print(f"  Delay Range: {config['delay_range']} seconds")
        print()


def load_custom_config(config_file_path):
    """Load custom configuration from file."""
    try:
        with open(config_file_path, 'r') as f:
            custom_config = json.load(f)
        print(f"✅ Loaded custom configuration from {config_file_path}")
        return custom_config
    except Exception as e:
        print(f"❌ Error loading custom configuration: {e}")
        return None


def create_output_directory(output_dir):
    """Create output directory if it doesn't exist."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created output directory: {output_dir}")
    return output_dir


def generate_filename(prefix="jobs", include_timestamp=True):
    """Generate filename with optional timestamp."""
    if include_timestamp:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"{prefix}_{timestamp}"
    return prefix


def run_scraper(args):
    """Run the job scraper with the given arguments."""
    print("🚀 Multi-Platform Job Application Automation Bot")
    print("=" * 60)
    
    # Create output directory
    output_dir = create_output_directory(args.output_dir)
    
    # Generate filename
    filename = args.filename or generate_filename()
    
    # Initialize scraper
    scraper = MultiPlatformJobScraper()
    
    # Configure search parameters
    search_params = {
        'keywords': args.keywords,
        'location': args.location,
        'remote': args.remote_only,
        'experience_level': args.experience_level
    }
    
    # Apply custom filters
    if args.exclude_senior:
        search_params['exclude_senior'] = True
    
    if args.min_salary:
        search_params['min_salary'] = args.min_salary
    
    # Determine which platforms to scrape
    if args.platforms:
        platforms_to_scrape = args.platforms
        print(f"🎯 Scraping specific platforms: {', '.join(platforms_to_scrape)}")
    else:
        platforms_to_scrape = [p for p, config in PLATFORM_CONFIG.items() if config['enabled']]
        print(f"🎯 Scraping all enabled platforms: {', '.join(platforms_to_scrape)}")
    
    # Update platform configurations based on arguments
    for platform in platforms_to_scrape:
        if platform in PLATFORM_CONFIG:
            PLATFORM_CONFIG[platform]['max_pages'] = args.max_pages
            PLATFORM_CONFIG[platform]['delay_range'] = (args.delay, args.delay + 1)
    
    # Display search configuration
    print(f"\n🔍 Search Configuration:")
    print(f"   Keywords: {search_params['keywords']}")
    print(f"   Location: {search_params['location']}")
    print(f"   Remote Only: {search_params.get('remote', False)}")
    print(f"   Experience Level: {search_params['experience_level']}")
    print(f"   Max Pages per Platform: {args.max_pages}")
    print(f"   Delay between Requests: {args.delay} seconds")
    
    if args.dry_run:
        print("\n🔍 DRY RUN MODE - No actual scraping will be performed")
        print("This would scrape the following platforms:")
        for platform in platforms_to_scrape:
            config = PLATFORM_CONFIG[platform]
            print(f"  - {config['name']}: {config['base_url']}")
        return
    
    print(f"\n⏳ Starting multi-platform scraping...")
    print(f"📁 Results will be saved to: {output_dir}/")
    
    # Run the scraper
    try:
        all_jobs = scraper.scrape_all_platforms(search_params)
        
        # Get summary statistics
        stats = scraper.get_summary_stats(all_jobs)
        
        # Display results summary
        if not args.quiet:
            print(f"\n📊 Scraping Results Summary:")
            print("-" * 40)
            print(f"Total platforms scraped: {stats['total_platforms']}")
            print(f"Total jobs found: {stats['total_jobs']}")
            print()
            
            for platform, job_count in stats['jobs_by_platform'].items():
                print(f"   {platform.title()}: {job_count} jobs")
        
        # Save results
        if args.format in ['json', 'both']:
            json_file = os.path.join(output_dir, f"{filename}.json")
            scraper.save_results(all_jobs, json_file)
            print(f"💾 JSON results saved to: {json_file}")
        
        if args.format in ['csv', 'both']:
            csv_file = os.path.join(output_dir, f"{filename}.csv")
            # Note: CSV export would need to be implemented in the scraper class
            print(f"💾 CSV export not yet implemented")
        
        print(f"\n✅ Multi-platform scraping completed successfully!")
        print(f"📊 Total jobs found: {stats['total_jobs']}")
        
    except KeyboardInterrupt:
        print("\n⚠️  Scraping interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error during scraping: {e}")
        sys.exit(1)


def main():
    """Main function to run the command-line interface."""
    parser = create_parser()
    args = parser.parse_args()
    
    # Handle special commands
    if args.list_platforms:
        list_platforms()
        return
    
    # Load custom configuration if specified
    if args.config_file:
        custom_config = load_custom_config(args.config_file)
        if custom_config:
            # Apply custom configuration
            # This would need to be implemented based on the config structure
            pass
    
    # Run the scraper
    run_scraper(args)


if __name__ == "__main__":
    main() 