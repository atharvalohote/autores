#!/usr/bin/env python3
"""
Complete Job Application System

Integrates job scraping, resume generation, and application automation for a complete job hunting solution.
"""

import json
import time
import os
from datetime import datetime
from typing import Dict, List, Optional
import webbrowser
from pathlib import Path

# Import our custom modules
try:
    from indian_job_scraper import IndianJobScraper
    from personalized_resume_generator import PersonalizedResumeGenerator
except ImportError:
    print("Warning: Some modules not found. Install required dependencies.")
    IndianJobScraper = None
    PersonalizedResumeGenerator = None


class CompleteJobSystem:
    """Complete job application system integrating all components."""
    
    def __init__(self):
        """Initialize the complete job system."""
        self.job_scraper = None
        self.resume_generator = None
        self.jobs_data = {}
        self.resume_files = {}
        
        # Initialize components
        self._initialize_components()
        
        # System configuration
        self.config = {
            'auto_open_jobs': True,
            'save_resumes': True,
            'resume_output_dir': 'generated_resumes',
            'jobs_output_dir': 'scraped_jobs',
            'max_jobs_per_platform': 20,
            'preferred_locations': ['Pune', 'Mumbai', 'Bangalore', 'Delhi', 'Hyderabad'],
            'preferred_keywords': ['python developer', 'software engineer', 'full stack developer', 'ai developer']
        }
    
    def _initialize_components(self):
        """Initialize system components."""
        try:
            if IndianJobScraper:
                self.job_scraper = IndianJobScraper(use_selenium=True)
                print("✅ Job scraper initialized successfully")
            else:
                print("❌ Job scraper not available")
        except Exception as e:
            print(f"❌ Failed to initialize job scraper: {e}")
        
        try:
            if PersonalizedResumeGenerator:
                self.resume_generator = PersonalizedResumeGenerator()
                print("✅ Resume generator initialized successfully")
            else:
                print("❌ Resume generator not available")
        except Exception as e:
            print(f"❌ Failed to initialize resume generator: {e}")
    
    def scrape_jobs(self, keywords: str = None, location: str = None, platforms: List[str] = None) -> Dict:
        """Scrape jobs from specified platforms."""
        if not self.job_scraper:
            print("❌ Job scraper not available")
            return {}
        
        if not keywords:
            keywords = input("Enter job keywords (e.g., 'python developer'): ").strip() or "python developer"
        
        if not location:
            location = input("Enter location (e.g., 'Pune'): ").strip() or "Pune"
        
        print(f"\n🔍 Scraping jobs for: {keywords}")
        print(f"📍 Location: {location}")
        print("⏳ This may take several minutes...")
        
        try:
            # Scrape jobs
            all_jobs = self.job_scraper.scrape_all_platforms(keywords, location)
            
            # Save results
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.config['jobs_output_dir']}/jobs_{keywords.replace(' ', '_')}_{location}_{timestamp}.json"
            
            # Ensure output directory exists
            os.makedirs(self.config['jobs_output_dir'], exist_ok=True)
            
            self.job_scraper.save_results(all_jobs, filename)
            
            # Store in memory
            self.jobs_data = all_jobs
            
            print(f"✅ Job scraping completed!")
            print(f"📊 Total jobs found: {sum(len(jobs) for jobs in all_jobs.values())}")
            print(f"💾 Results saved to: {filename}")
            
            return all_jobs
            
        except Exception as e:
            print(f"❌ Error during job scraping: {e}")
            return {}
    
    def generate_resumes(self, job_title: str = None) -> Dict[str, str]:
        """Generate personalized resumes for job applications."""
        if not self.resume_generator:
            print("❌ Resume generator not available")
            return {}
        
        if not job_title:
            job_title = input("Enter target job title: ").strip()
            if not job_title:
                job_title = "Software Developer"
        
        print(f"\n📝 Generating resumes for: {job_title}")
        
        try:
            # Ensure output directory exists
            os.makedirs(self.config['resume_output_dir'], exist_ok=True)
            
            # Generate all template variations
            generated_files = self.resume_generator.generate_all_templates(
                job_title, 
                self.config['resume_output_dir']
            )
            
            # Store in memory
            self.resume_files = generated_files
            
            print(f"✅ Resume generation completed!")
            print(f"📄 Generated {len(generated_files)} resume templates:")
            
            for template, filename in generated_files.items():
                print(f"   {template.title()}: {filename}")
            
            return generated_files
            
        except Exception as e:
            print(f"❌ Error during resume generation: {e}")
            return {}
    
    def analyze_jobs(self, jobs_data: Dict = None) -> Dict:
        """Analyze scraped jobs for insights and recommendations."""
        if not jobs_data:
            jobs_data = self.jobs_data
        
        if not jobs_data:
            print("❌ No jobs data available for analysis")
            return {}
        
        print("\n📊 Analyzing job data...")
        
        analysis = {
            'total_jobs': 0,
            'jobs_by_platform': {},
            'jobs_by_location': {},
            'salary_ranges': {},
            'experience_requirements': {},
            'top_companies': {},
            'skill_mentions': {},
            'recommendations': []
        }
        
        # Collect statistics
        for platform, jobs in jobs_data.items():
            analysis['jobs_by_platform'][platform] = len(jobs)
            analysis['total_jobs'] += len(jobs)
            
            for job in jobs:
                # Location analysis
                location = job.get('location', 'Unknown')
                if location not in analysis['jobs_by_location']:
                    analysis['jobs_by_location'][location] = 0
                analysis['jobs_by_location'][location] += 1
                
                # Company analysis
                company = job.get('company', 'Unknown')
                if company not in analysis['top_companies']:
                    analysis['top_companies'][company] = 0
                analysis['top_companies'][company] += 1
                
                # Experience analysis
                experience = job.get('experience', 'Unknown')
                if experience not in analysis['experience_requirements']:
                    analysis['experience_requirements'][experience] = 0
                analysis['experience_requirements'][experience] += 1
        
        # Generate recommendations
        if analysis['total_jobs'] > 0:
            analysis['recommendations'].append(f"Found {analysis['total_jobs']} job opportunities across {len(analysis['jobs_by_platform'])} platforms")
            
            # Top platform recommendation
            top_platform = max(analysis['jobs_by_platform'].items(), key=lambda x: x[1])
            analysis['recommendations'].append(f"Focus on {top_platform[0]} - {top_platform[1]} jobs available")
            
            # Location recommendation
            if analysis['jobs_by_location']:
                top_location = max(analysis['jobs_by_location'].items(), key=lambda x: x[1])
                analysis['recommendations'].append(f"Most opportunities in {top_location[0]} ({top_location[1]} jobs)")
        
        return analysis
    
    def display_job_analysis(self, analysis: Dict):
        """Display job analysis results."""
        if not analysis:
            return
        
        print("\n" + "="*60)
        print("📊 JOB MARKET ANALYSIS")
        print("="*60)
        
        print(f"\n🔢 Total Jobs Found: {analysis['total_jobs']}")
        
        print(f"\n🌐 Jobs by Platform:")
        for platform, count in analysis['jobs_by_platform'].items():
            print(f"   {platform.replace('_', ' ').title()}: {count} jobs")
        
        print(f"\n📍 Top Locations:")
        sorted_locations = sorted(analysis['jobs_by_location'].items(), key=lambda x: x[1], reverse=True)[:5]
        for location, count in sorted_locations:
            print(f"   {location}: {count} jobs")
        
        print(f"\n🏢 Top Companies:")
        sorted_companies = sorted(analysis['top_companies'].items(), key=lambda x: x[1], reverse=True)[:5]
        for company, count in sorted_companies:
            print(f"   {company}: {count} jobs")
        
        print(f"\n💡 Recommendations:")
        for rec in analysis['recommendations']:
            print(f"   • {rec}")
    
    def apply_to_jobs(self, jobs_data: Dict = None, max_applications: int = 10):
        """Apply to selected jobs (opens job URLs in browser)."""
        if not jobs_data:
            jobs_data = self.jobs_data
        
        if not jobs_data:
            print("❌ No jobs data available for applications")
            return
        
        print(f"\n🚀 Job Application Assistant")
        print("="*50)
        
        # Collect all jobs
        all_jobs = []
        for platform, jobs in jobs_data.items():
            for job in jobs:
                job['platform'] = platform
                all_jobs.append(job)
        
        if not all_jobs:
            print("❌ No jobs found to apply to")
            return
        
        # Sort jobs by relevance (you can customize this logic)
        all_jobs.sort(key=lambda x: (
            'python' in x.get('title', '').lower(),
            'developer' in x.get('title', '').lower(),
            'engineer' in x.get('title', '').lower()
        ), reverse=True)
        
        print(f"📋 Found {len(all_jobs)} total jobs")
        print(f"🎯 Will open up to {max_applications} most relevant jobs")
        
        # Ask user if they want to proceed
        proceed = input("\nProceed with opening job applications? (y/n): ").strip().lower()
        if proceed != 'y':
            print("❌ Application process cancelled")
            return
        
        # Open jobs in browser
        opened_count = 0
        for i, job in enumerate(all_jobs[:max_applications]):
            try:
                title = job.get('title', 'Unknown Position')
                company = job.get('company', 'Unknown Company')
                url = job.get('url', '')
                platform = job.get('platform', 'Unknown')
                
                if url and url != 'N/A':
                    print(f"\n🔗 Opening: {title} at {company} ({platform})")
                    print(f"   URL: {url}")
                    
                    # Open in browser
                    webbrowser.open(url)
                    
                    opened_count += 1
                    
                    # Ask user if they want to continue
                    if opened_count < max_applications:
                        continue_choice = input("Continue to next job? (y/n): ").strip().lower()
                        if continue_choice != 'y':
                            break
                    
                    # Small delay between openings
                    time.sleep(2)
                else:
                    print(f"⚠️  Skipping {title} - No URL available")
                    
            except Exception as e:
                print(f"❌ Error opening job {i+1}: {e}")
                continue
        
        print(f"\n✅ Application process completed!")
        print(f"🌐 Opened {opened_count} job applications in browser")
        print(f"💡 Remember to:")
        print(f"   • Customize your resume for each position")
        print(f"   • Write personalized cover letters")
        print(f"   • Follow up after applications")
    
    def run_complete_workflow(self):
        """Run the complete job application workflow."""
        print("🚀 COMPLETE JOB APPLICATION SYSTEM")
        print("="*60)
        print("This system will help you:")
        print("1. Scrape jobs from Indian job platforms")
        print("2. Generate personalized resumes")
        print("3. Analyze job market trends")
        print("4. Apply to relevant positions")
        print("="*60)
        
        try:
            # Step 1: Scrape jobs
            print("\n📋 STEP 1: Job Scraping")
            print("-" * 30)
            jobs_data = self.scrape_jobs()
            
            if not jobs_data:
                print("❌ No jobs found. Exiting workflow.")
                return
            
            # Step 2: Generate resumes
            print("\n📝 STEP 2: Resume Generation")
            print("-" * 30)
            resume_files = self.generate_resumes()
            
            if not resume_files:
                print("⚠️  Resume generation failed. Continuing with job analysis.")
            
            # Step 3: Analyze jobs
            print("\n📊 STEP 3: Job Market Analysis")
            print("-" * 30)
            analysis = self.analyze_jobs(jobs_data)
            self.display_job_analysis(analysis)
            
            # Step 4: Apply to jobs
            print("\n🚀 STEP 4: Job Applications")
            print("-" * 30)
            self.apply_to_jobs(jobs_data)
            
            print("\n🎉 Workflow completed successfully!")
            print("\n📁 Generated files:")
            if resume_files:
                print("   Resumes:", self.config['resume_output_dir'])
            print("   Jobs data:", self.config['jobs_output_dir'])
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Workflow interrupted by user")
        except Exception as e:
            print(f"\n❌ Error during workflow: {e}")
    
    def cleanup(self):
        """Clean up system resources."""
        if self.job_scraper:
            self.job_scraper.close()
        print("🧹 System cleanup completed")


def main():
    """Main function to run the complete job system."""
    system = CompleteJobSystem()
    
    try:
        while True:
            print("\n" + "="*60)
            print("🎯 COMPLETE JOB APPLICATION SYSTEM")
            print("="*60)
            print("1. Scrape Jobs")
            print("2. Generate Resumes")
            print("3. Analyze Job Market")
            print("4. Apply to Jobs")
            print("5. Run Complete Workflow")
            print("6. Exit")
            print("="*60)
            
            choice = input("\nChoose an option (1-6): ").strip()
            
            if choice == '1':
                system.scrape_jobs()
                
            elif choice == '2':
                system.generate_resumes()
                
            elif choice == '3':
                if system.jobs_data:
                    analysis = system.analyze_jobs()
                    system.display_job_analysis(analysis)
                else:
                    print("❌ No jobs data available. Please scrape jobs first.")
                
            elif choice == '4':
                if system.jobs_data:
                    system.apply_to_jobs()
                else:
                    print("❌ No jobs data available. Please scrape jobs first.")
                
            elif choice == '5':
                system.run_complete_workflow()
                
            elif choice == '6':
                print("👋 Thank you for using the Complete Job Application System!")
                break
                
            else:
                print("❌ Invalid choice. Please try again.")
                
    except KeyboardInterrupt:
        print("\n\n⚠️  System interrupted by user")
    except Exception as e:
        print(f"\n❌ System error: {e}")
    finally:
        system.cleanup()


if __name__ == "__main__":
    main()


