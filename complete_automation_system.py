#!/usr/bin/env python3
"""
Complete Job Application Automation System

This system automatically:
1. Scrapes jobs from 10+ platforms
2. Stores all your personal details
3. Auto-fills every application form
4. Uploads resumes automatically
5. Submits applications without manual work
"""

import json
import os
import time
import threading
from datetime import datetime
from typing import Dict, List, Optional

# Import our modules
try:
    from personal_details_manager import PersonalDetailsManager
    from super_scraper import SuperJobScraper
    from resume_editor import ResumeEditor
    from job_applicator import JobApplicator
    MODULES_AVAILABLE = True
except ImportError as e:
    print(f"❌ Some modules not available: {e}")
    print("Please ensure all required modules are installed.")
    MODULES_AVAILABLE = False


class CompleteAutomationSystem:
    """Complete automation system for job applications."""
    
    def __init__(self):
        """Initialize the complete automation system."""
        if not MODULES_AVAILABLE:
            raise ImportError("Required modules not available")
        
        print("🚀 Initializing Complete Job Application Automation System...")
        
        # Initialize components
        self.details_manager = PersonalDetailsManager()
        self.job_scraper = SuperJobScraper()
        self.resume_editor = ResumeEditor()
        self.job_applicator = None  # Will be initialized when needed
        
        # Load personal details
        self.personal_details = self.details_manager.get_details()
        
        # Check if personal details are complete
        if not self.personal_details.first_name:
            print("⚠️  Personal details not found. Please set them up first.")
            self.details_manager.setup_wizard()
            self.personal_details = self.details_manager.get_details()
        
        print("✅ System initialized successfully!")
        print(f"👤 User: {self.personal_details.first_name} {self.personal_details.last_name}")
        print(f"📧 Email: {self.personal_details.email}")
        print(f"🛠️  Skills: {', '.join(self.personal_details.skills[:5])}")
    
    def run_complete_automation(self, keywords: str, location: str, auto_apply: bool = True):
        """
        Run the complete automation process.
        
        Args:
            keywords: Job search keywords
            location: Job search location
            auto_apply: Whether to automatically apply to jobs
        """
        print(f"\n🎯 Starting Complete Automation Process")
        print("=" * 60)
        print(f"🔍 Keywords: {keywords}")
        print(f"📍 Location: {location}")
        print(f"🤖 Auto-apply: {'Yes' if auto_apply else 'No'}")
        print()
        
        # Step 1: Scrape jobs from all platforms
        print("📡 Step 1: Scraping jobs from all platforms...")
        all_jobs = self.job_scraper.scrape_all_platforms(keywords, location)
        
        # Save scraped jobs
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        jobs_filename = f"scraped_jobs_{timestamp}.json"
        self.job_scraper.save_results(all_jobs, jobs_filename)
        
        # Step 2: Process and filter jobs
        print("\n🔍 Step 2: Processing and filtering jobs...")
        processed_jobs = self._process_jobs(all_jobs)
        
        if not processed_jobs:
            print("❌ No suitable jobs found for automation.")
            return
        
        print(f"✅ Found {len(processed_jobs)} suitable jobs for automation")
        
        # Step 3: Customize resumes for each job
        print("\n📝 Step 3: Customizing resumes for each job...")
        customized_resumes = self._customize_resumes_for_jobs(processed_jobs)
        
        # Step 4: Auto-apply to jobs (if enabled)
        if auto_apply:
            print("\n🤖 Step 4: Automatically applying to jobs...")
            self._auto_apply_to_jobs(processed_jobs, customized_resumes)
        else:
            print("\n⏸️  Step 4: Auto-apply disabled. Jobs are ready for manual review.")
        
        # Final summary
        print(f"\n🎉 Complete Automation Process Finished!")
        print(f"📊 Total jobs processed: {len(processed_jobs)}")
        print(f"💾 Scraped jobs saved to: {jobs_filename}")
        
        if auto_apply:
            print(f"🤖 Auto-applications completed!")
    
    def _process_jobs(self, all_jobs: Dict[str, List[Dict]]) -> List[Dict]:
        """Process and filter scraped jobs."""
        processed_jobs = []
        
        for platform, jobs in all_jobs.items():
            for job in jobs:
                # Basic validation
                if not job.get('title') or not job.get('url') or job.get('url') == 'N/A':
                    continue
                
                # Add platform info
                job['platform'] = platform
                job['processed_at'] = datetime.now().isoformat()
                
                # Add to processed jobs
                processed_jobs.append(job)
        
        return processed_jobs
    
    def _customize_resumes_for_jobs(self, jobs: List[Dict]) -> Dict[str, str]:
        """Customize resumes for each job."""
        customized_resumes = {}
        
        print(f"  Customizing resumes for {len(jobs)} jobs...")
        
        for i, job in enumerate(jobs, 1):
            try:
                print(f"    [{i}/{len(jobs)}] Customizing for: {job['title']} at {job['company']}")
                
                # Create job info for resume customization
                job_info = {
                    'title': job['title'],
                    'company': job['company'],
                    'location': job.get('location', ''),
                    'platform': job['platform']
                }
                
                # Generate job description (simplified - in real usage, you'd fetch this)
                job_description = f"Looking for a {job['title']} position at {job['company']}. "
                job_description += f"Location: {job.get('location', 'N/A')}. "
                job_description += f"Platform: {job['platform']}."
                
                # Customize resume
                customized_resume = self.resume_editor.customize_resume(job_info, job_description)
                
                # Save customized resume
                resume_filename = f"customized_resume_{job['platform']}_{i}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                if resume_filename and resume_filename.strip():
                    self.resume_editor.save_resume(customized_resume, resume_filename)
                else:
                    logger.warning(f"Invalid resume filename for job {i}")
                    continue
                
                customized_resumes[job['url']] = resume_filename
                
                print(f"      ✅ Resume customized and saved: {resume_filename}")
                
            except Exception as e:
                print(f"      ❌ Error customizing resume: {e}")
                continue
        
        return customized_resumes
    
    def _auto_apply_to_jobs(self, jobs: List[Dict], customized_resumes: Dict[str, str]):
        """Automatically apply to jobs."""
        if not self.job_applicator:
            print("  Initializing job applicator...")
            self.job_applicator = JobApplicator(headless=False)  # Set to True for headless mode
        
        print(f"  Starting auto-applications to {len(jobs)} jobs...")
        
        successful_applications = 0
        failed_applications = 0
        
        for i, job in enumerate(jobs, 1):
            try:
                print(f"    [{i}/{len(jobs)}] Applying to: {job['title']} at {job['company']}")
                
                # Get customized resume path
                resume_path = customized_resumes.get(job['url'])
                if not resume_path or not os.path.exists(resume_path):
                    print(f"      ⚠️  Customized resume not found, using default")
                    resume_path = "resume.pdf"  # Default resume
                
                # Apply to job
                success = self.job_applicator.apply_to_job(job, resume_path)
                
                if success:
                    successful_applications += 1
                    print(f"      ✅ Application successful!")
                else:
                    failed_applications += 1
                    print(f"      ❌ Application failed")
                
                # Add delay between applications
                time.sleep(random.uniform(3, 7))
                
            except Exception as e:
                failed_applications += 1
                print(f"      ❌ Error applying to job: {e}")
                continue
        
        print(f"\n  📊 Auto-application Results:")
        print(f"    ✅ Successful: {successful_applications}")
        print(f"    ❌ Failed: {failed_applications}")
        print(f"    📈 Success Rate: {(successful_applications / len(jobs) * 100):.1f}%")
    
    def setup_personal_details(self):
        """Set up personal details if not already configured."""
        if not self.personal_details.first_name:
            print("Setting up personal details...")
            self.details_manager.setup_wizard()
            self.personal_details = self.details_manager.get_details()
            print("✅ Personal details configured!")
        else:
            print("Personal details already configured.")
    
    def display_status(self):
        """Display current system status."""
        print("\n📊 System Status")
        print("=" * 40)
        print(f"👤 User: {self.personal_details.first_name} {self.personal_details.last_name}")
        print(f"📧 Email: {self.personal_details.email}")
        print(f"🏠 Location: {self.personal_details.city}, {self.personal_details.state}")
        print(f"💼 Current Role: {self.personal_details.current_title} at {self.personal_details.current_company}")
        print(f"🛠️  Skills: {', '.join(self.personal_details.skills[:5])}")
        print(f"🎓 Education: {self.personal_details.highest_degree} in {self.personal_details.field_of_study}")
        print(f"🌐 LinkedIn: {self.personal_details.linkedin_url}")
        print(f"💻 GitHub: {self.personal_details.github_url}")
    
    def cleanup(self):
        """Clean up resources."""
        if self.job_applicator:
            self.job_applicator.close()
        print("🧹 Cleanup completed")


def main():
    """Main function to run the complete automation system."""
    print("🚀 Complete Job Application Automation System")
    print("=" * 60)
    print("This system will automatically:")
    print("1. Scrape jobs from 10+ platforms")
    print("2. Store all your personal details")
    print("3. Auto-fill every application form")
    print("4. Upload resumes automatically")
    print("5. Submit applications without manual work")
    print()
    
    try:
        # Initialize the system
        automation_system = CompleteAutomationSystem()
        
        # Display current status
        automation_system.display_status()
        
        # Ask user what they want to do
        print("\n🎯 What would you like to do?")
        print("1. Run complete automation (scrape + auto-apply)")
        print("2. Scrape jobs only (no auto-apply)")
        print("3. Update personal details")
        print("4. Display system status")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            # Complete automation
            keywords = input("Enter job keywords (e.g., 'python developer'): ").strip() or "python developer"
            location = input("Enter location (e.g., 'United States'): ").strip() or "United States"
            
            print(f"\n🚀 Starting complete automation...")
            automation_system.run_complete_automation(keywords, location, auto_apply=True)
            
        elif choice == "2":
            # Scrape jobs only
            keywords = input("Enter job keywords (e.g., 'python developer'): ").strip() or "python developer"
            location = input("Enter location (e.g., 'United States'): ").strip() or "United States"
            
            print(f"\n📡 Starting job scraping only...")
            automation_system.run_complete_automation(keywords, location, auto_apply=False)
            
        elif choice == "3":
            # Update personal details
            automation_system.setup_personal_details()
            
        elif choice == "4":
            # Display status
            automation_system.display_status()
            
        elif choice == "5":
            print("👋 Goodbye!")
            return
            
        else:
            print("❌ Invalid choice. Please try again.")
        
        # Cleanup
        automation_system.cleanup()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please check that all required modules are available.")


if __name__ == "__main__":
    main() 