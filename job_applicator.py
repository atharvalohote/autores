#!/usr/bin/env python3
"""
Job Application Automation System

This module automatically applies to jobs by filling out application forms.
"""

import time
import json
import logging
from typing import Dict, List
from datetime import datetime
import os

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.options import Options
    SELENIUM_AVAILABLE = True
except ImportError:
    SELENIUM_AVAILABLE = False

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobApplicator:
    """Automatically applies to jobs using browser automation."""
    
    def __init__(self, headless: bool = False):
        """Initialize the Job Applicator."""
        self.driver = None
        self.headless = headless
        
        # Application data template
        self.application_data = {
            'first_name': 'Your First Name',
            'last_name': 'Your Last Name',
            'email': 'your.email@example.com',
            'phone': '(555) 123-4567',
            'address': 'Your Address',
            'city': 'Your City',
            'state': 'Your State',
            'zip_code': '12345'
        }
    
    def setup_driver(self):
        """Set up the web driver."""
        if not SELENIUM_AVAILABLE:
            raise ImportError("Selenium not available")
        
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless")
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(5)
        logger.info("Web driver initialized")
    
    def apply_to_job(self, job_info: Dict, resume_path: str) -> bool:
        """Apply to a specific job."""
        if not self.driver:
            self.setup_driver()
        
        try:
            job_url = job_info.get('url', '')
            if not job_url:
                return False
            
            logger.info(f"Applying to {job_info.get('title', 'Unknown')} at {job_info.get('company', 'Unknown')}")
            
            # Navigate to job page
            self.driver.get(job_url)
            time.sleep(3)
            
            # Look for apply button
            apply_button = self._find_apply_button()
            if not apply_button:
                logger.warning("Apply button not found")
                return False
            
            # Click apply button
            apply_button.click()
            time.sleep(3)
            
            # Fill form
            self._fill_form(resume_path)
            
            # Submit
            return self._submit_form()
            
        except Exception as e:
            logger.error(f"Error applying to job: {e}")
            return False
    
    def _find_apply_button(self):
        """Find the apply button."""
        selectors = [
            'button[data-testid="apply-button"]',
            'button:contains("Apply")',
            'a[href*="apply"]',
            '.apply-button'
        ]
        
        for selector in selectors:
            try:
                if 'contains' in selector:
                    elements = self.driver.find_elements(By.TAG_NAME, "button")
                    for element in elements:
                        if "apply" in element.text.lower():
                            return element
                else:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element.is_displayed():
                        return element
            except:
                continue
        return None
    
    def _fill_form(self, resume_path: str):
        """Fill the application form."""
        try:
            # Fill personal info
            self._fill_field('input[name="firstName"]', self.application_data['first_name'])
            self._fill_field('input[name="lastName"]', self.application_data['last_name'])
            self._fill_field('input[name="email"]', self.application_data['email'])
            self._fill_field('input[name="phone"]', self.application_data['phone'])
            
            # Upload resume
            if resume_path and os.path.exists(resume_path):
                self._upload_file('input[type="file"]', resume_path)
            
        except Exception as e:
            logger.error(f"Error filling form: {e}")
    
    def _fill_field(self, selector: str, value: str):
        """Fill a form field."""
        try:
            element = self.driver.find_element(By.CSS_SELECTOR, selector)
            element.clear()
            element.send_keys(value)
            time.sleep(0.5)
        except:
            pass
    
    def _upload_file(self, selector: str, file_path: str):
        """Upload a file."""
        try:
            file_input = self.driver.find_element(By.CSS_SELECTOR, selector)
            file_input.send_keys(file_path)
            time.sleep(2)
        except Exception as e:
            logger.error(f"Error uploading file: {e}")
    
    def _submit_form(self) -> bool:
        """Submit the form."""
        try:
            submit_button = self.driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
            submit_button.click()
            time.sleep(5)
            return True
        except:
            return False
    
    def apply_to_multiple_jobs(self, jobs: List[Dict], resume_path: str) -> Dict:
        """Apply to multiple jobs."""
        results = {
            'total_jobs': len(jobs),
            'successful': 0,
            'failed': 0,
            'details': []
        }
        
        for i, job in enumerate(jobs, 1):
            logger.info(f"Applying to job {i}/{len(jobs)}")
            
            success = self.apply_to_job(job, resume_path)
            
            result = {
                'job_title': job.get('title', 'Unknown'),
                'company': job.get('company', 'Unknown'),
                'success': success,
                'timestamp': datetime.now().isoformat()
            }
            
            results['details'].append(result)
            
            if success:
                results['successful'] += 1
            else:
                results['failed'] += 1
            
            time.sleep(5)
        
        return results
    
    def close(self):
        """Close the driver."""
        if self.driver:
            self.driver.quit()


def main():
    """Example usage."""
    print("🎯 Job Application Automation")
    
    applicator = JobApplicator(headless=False)
    
    jobs = [
        {
            'title': 'Python Developer',
            'company': 'TechCorp',
            'url': 'https://example.com/job1'
        }
    ]
    
    resume_path = "customized_resumes/resume.txt"
    
    try:
        results = applicator.apply_to_multiple_jobs(jobs, resume_path)
        print(f"Applied to {results['successful']}/{results['total_jobs']} jobs")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        applicator.close()


if __name__ == "__main__":
    main() 