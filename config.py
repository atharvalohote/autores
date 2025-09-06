#!/usr/bin/env python3
"""
Configuration file for the Multi-Platform Job Scraper

This file contains all the configurable parameters for the job scraping bot,
including search criteria, platform settings, and scraping preferences.
"""

# Search Configuration
SEARCH_CONFIG = {
    # Job search keywords (can be multiple terms)
    'keywords': [
        'python developer',
        'software engineer',
        'full stack developer',
        'backend developer',
        'data scientist',
        'machine learning engineer',
        'devops engineer',
        'product manager'
    ],
    
    # Location preferences
    'locations': [
        'United States',
        'Remote',
        'New York, NY',
        'San Francisco, CA',
        'Austin, TX',
        'Seattle, WA',
        'Boston, MA'
    ],
    
    # Experience level preferences
    'experience_levels': [
        'entry',
        'mid',
        'senior',
        'lead',
        'principal'
    ],
    
    # Job type preferences
    'job_types': [
        'fulltime',
        'parttime',
        'contract',
        'internship'
    ],
    
    # Remote work preferences
    'remote_options': [
        'remote',
        'hybrid',
        'onsite'
    ],
    
    # Salary preferences (in USD)
    'salary_range': {
        'min': 50000,
        'max': 200000
    },
    
    # Company size preferences
    'company_sizes': [
        'startup',      # 1-50 employees
        'small',        # 51-200 employees
        'medium',       # 201-1000 employees
        'large',        # 1001+ employees
        'enterprise'    # Fortune 500
    ],
    
    # Industry preferences
    'industries': [
        'technology',
        'finance',
        'healthcare',
        'ecommerce',
        'education',
        'consulting',
        'media',
        'real estate'
    ]
}

# Platform Configuration
PLATFORM_CONFIG = {
    'linkedin': {
        'enabled': True,
        'name': 'LinkedIn Jobs',
        'base_url': 'https://www.linkedin.com/jobs/search/',
        'max_pages': 10,
        'delay_range': (3, 7),  # seconds between requests
        'search_params': {
            'f_TPR': 'r86400',  # Last 24 hours
            'f_WT': '2',        # Remote
            'f_E': '1,2,3,4',  # Experience levels
            'f_JT': 'F',        # Full-time
            'f_C': '1,2,3,4,5' # Company sizes
        }
    },
    
    'indeed': {
        'enabled': True,
        'name': 'Indeed',
        'base_url': 'https://www.indeed.com/jobs',
        'max_pages': 8,
        'delay_range': (2, 5),
        'search_params': {
            'fromage': '1',      # Last 24 hours
            'remotejob': '1',    # Remote jobs
            'jt': 'permanent',   # Job type
            'explvl': 'entry_level,mid_level,senior_level'
        }
    },
    
    'glassdoor': {
        'enabled': True,
        'name': 'Glassdoor',
        'base_url': 'https://www.glassdoor.com/Job/',
        'max_pages': 6,
        'delay_range': (4, 8),
        'search_params': {
            'fromAge': '1',      # Last 24 hours
            'jobType': 'fulltime',
            'remoteWorkType': '1',
            'seniorityType': 'all',
            'radius': '100'
        }
    },
    
    'ziprecruiter': {
        'enabled': True,
        'name': 'ZipRecruiter',
        'base_url': 'https://www.ziprecruiter.com/candidate/search',
        'max_pages': 5,
        'delay_range': (3, 6),
        'search_params': {
            'days': '1',         # Last 24 hours
            'radius': '25',
            'job_type': 'full_time'
        }
    },
    
    'monster': {
        'enabled': True,
        'name': 'Monster',
        'base_url': 'https://www.monster.com/jobs/search/',
        'max_pages': 5,
        'delay_range': (2, 4),
        'search_params': {
            'tm': '1',           # Last 24 hours
            'stpage': 1,
            'job_type': 'full_time'
        }
    },
    
    'careerbuilder': {
        'enabled': False,  # Disabled by default
        'name': 'CareerBuilder',
        'base_url': 'https://www.careerbuilder.com/jobs',
        'max_pages': 4,
        'delay_range': (3, 6),
        'search_params': {
            'posted': '1',       # Last 24 hours
            'remote': '1',
            'job_type': 'full_time'
        }
    },
    
    'simplyhired': {
        'enabled': False,  # Disabled by default
        'name': 'SimplyHired',
        'base_url': 'https://www.simplyhired.com/search',
        'max_pages': 4,
        'delay_range': (2, 5),
        'search_params': {
            'posted': '1',       # Last 24 hours
            'remote': '1'
        }
    },
    
    'angelist': {
        'enabled': False,  # Disabled by default
        'name': 'AngelList',
        'base_url': 'https://angel.co/jobs',
        'max_pages': 3,
        'delay_range': (4, 8),
        'search_params': {
            'remote': 'true',
            'type': 'full-time'
        }
    }
}

# Scraping Configuration
SCRAPING_CONFIG = {
    # Rate limiting
    'delay_between_platforms': (5, 10),  # seconds between platforms
    'delay_between_requests': (2, 5),    # seconds between requests within platform
    
    # Retry settings
    'max_retries': 3,
    'retry_delay': 10,  # seconds
    
    # Timeout settings
    'request_timeout': 15,  # seconds
    'page_load_timeout': 30,  # seconds
    
    # Output settings
    'save_to_json': True,
    'save_to_csv': True,
    'save_to_database': False,
    
    # Logging settings
    'log_level': 'INFO',
    'log_to_file': True,
    'log_filename': 'job_scraper.log'
}

# Output Configuration
OUTPUT_CONFIG = {
    # File naming
    'output_directory': 'scraped_jobs',
    'filename_prefix': 'jobs',
    'include_timestamp': True,
    
    # Data format
    'include_metadata': True,
    'include_raw_html': False,  # Set to True for debugging
    
    # Export formats
    'export_formats': ['json', 'csv'],
    
    # CSV settings
    'csv_delimiter': ',',
    'csv_encoding': 'utf-8'
}

# Notification Configuration
NOTIFICATION_CONFIG = {
    'email_notifications': False,
    'email_settings': {
        'smtp_server': 'smtp.gmail.com',
        'smtp_port': 587,
        'sender_email': 'your-email@gmail.com',
        'sender_password': 'your-app-password',
        'recipient_email': 'your-email@gmail.com'
    },
    
    'slack_notifications': False,
    'slack_settings': {
        'webhook_url': 'your-slack-webhook-url',
        'channel': '#job-alerts'
    },
    
    'discord_notifications': False,
    'discord_settings': {
        'webhook_url': 'your-discord-webhook-url'
    }
}

# Filtering Configuration
FILTER_CONFIG = {
    # Job title filters (exclude jobs with these terms)
    'exclude_keywords': [
        'senior',
        'lead',
        'principal',
        'architect',
        'manager',
        'director',
        'vp',
        'cto',
        'ceo'
    ],
    
    # Company filters (exclude these companies)
    'exclude_companies': [
        'amazon',
        'google',
        'facebook',
        'microsoft',
        'apple'
    ],
    
    # Location filters (exclude these locations)
    'exclude_locations': [
        'india',
        'china',
        'russia'
    ],
    
    # Minimum requirements
    'min_salary': 50000,
    'min_company_rating': 3.0,  # If available
    
    # Duplicate detection
    'detect_duplicates': True,
    'duplicate_threshold': 0.8  # Similarity threshold (0-1)
}

# Database Configuration (if using database storage)
DATABASE_CONFIG = {
    'enabled': False,
    'type': 'sqlite',  # sqlite, postgresql, mysql
    'connection_string': 'sqlite:///jobs.db',
    'table_name': 'job_listings',
    
    # PostgreSQL settings
    'postgresql': {
        'host': 'localhost',
        'port': 5432,
        'database': 'job_scraper',
        'username': 'username',
        'password': 'password'
    },
    
    # MySQL settings
    'mysql': {
        'host': 'localhost',
        'port': 3306,
        'database': 'job_scraper',
        'username': 'username',
        'password': 'password'
    }
}

# Advanced Configuration
ADVANCED_CONFIG = {
    # Proxy settings (for avoiding IP blocks)
    'use_proxies': False,
    'proxy_list': [
        # Add your proxy servers here
        # 'http://proxy1:port',
        # 'http://proxy2:port'
    ],
    
    # User agent rotation
    'rotate_user_agents': True,
    'user_agents': [
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    ],
    
    # Session management
    'maintain_sessions': True,
    'session_timeout': 3600,  # 1 hour
    
    # Headless browser options
    'use_selenium': False,
    'selenium_options': {
        'headless': True,
        'window_size': '1920,1080',
        'user_data_dir': None
    }
} 