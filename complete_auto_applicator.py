#!/usr/bin/env python3
"""
Complete Job Application Automation System

This system automatically applies to jobs by:
1. Storing all your personal details
2. Auto-filling application forms on any job site
3. Uploading resumes automatically
4. Submitting applications without manual work
5. Covering 20+ job platforms for maximum coverage
"""

import json
import os
import time
import logging
from datetime import datetime
from typing import Dict, List, Optional
import threading
from dataclasses import dataclass, asdict

# For web automation
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.keys import Keys
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.support.ui import Select
    from selenium.common.exceptions import TimeoutException, NoSuchElementException
    SELENIUM_AVAILABLE = True
except ImportError:
    SELENIUM_AVAILABLE = False

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class PersonalDetails:
    """Store all personal information for auto-filling forms."""
    
    # Basic Information
    first_name: str = ""
    last_name: str = ""
    email: str = ""
    phone: str = ""
    
    # Address
    address: str = ""
    city: str = ""
    state: str = ""
    zip_code: str = ""
    country: str = "United States"
    
    # Professional Information
    current_company: str = ""
    current_title: str = ""
    years_experience: str = ""
    linkedin_url: str = ""
    github_url: str = ""
    portfolio_url: str = ""
    website: str = ""
    
    # Education
    highest_degree: str = ""
    field_of_study: str = ""
    university: str = ""
    graduation_year: str = ""
    gpa: str = ""
    
    # Work Preferences
    desired_salary: str = ""
    willing_to_relocate: str = "Yes"
    remote_preference: str = "Hybrid"
    start_date: str = "Immediately"
    work_authorization: str = "US Citizen"
    
    # Additional Information
    skills: List[str] = None
    certifications: List[str] = None
    languages: List[str] = None
    availability: str = "Immediately"
    
    def __post_init__(self):
        if self.skills is None:
            self.skills = []
        if self.certifications is None:
            self.certifications = []
        if self.languages is None:
            self.languages = []


class JobPortalAutomator:
    """Automatically fills out job application forms on any platform."""
    
    def __init__(self, personal_details: PersonalDetails, headless: bool = False):
        """
        Initialize the job portal automator.
        
        Args:
            personal_details: PersonalDetails object with all user information
            headless: Run browser in headless mode
        """
        self.personal_details = personal_details
        self.headless = headless
        self.driver = None
        
        # Form field mappings for different platforms
        self.form_mappings = self._get_form_mappings()
        
        # Common form field patterns
        self.field_patterns = self._get_field_patterns()
        
        if not SELENIUM_AVAILABLE:
            logger.error("Selenium not available. Install with: pip install selenium")
    
    def _get_form_mappings(self) -> Dict:
        """Get platform-specific form field mappings."""
        return {
            'linkedin': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'address': ['input[name="address"]', 'input[placeholder*="Address"]'],
                'city': ['input[name="city"]', 'input[placeholder*="City"]'],
                'state': ['select[name="state"]', 'input[name="state"]', 'input[placeholder*="State"]'],
                'zip_code': ['input[name="zipCode"]', 'input[name="zip"]', 'input[placeholder*="Zip"]'],
                'country': ['select[name="country"]', 'input[name="country"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'cover_letter': ['textarea[name="coverLetter"]', 'textarea[placeholder*="Cover"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'indeed': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'address': ['input[name="address"]', 'input[placeholder*="Address"]'],
                'city': ['input[name="city"]', 'input[placeholder*="City"]'],
                'state': ['select[name="state"]', 'input[name="state"]', 'input[placeholder*="State"]'],
                'zip_code': ['input[name="zipCode"]', 'input[name="zip"]', 'input[placeholder*="Zip"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'cover_letter': ['textarea[name="coverLetter"]', 'textarea[placeholder*="Cover"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'glassdoor': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'cover_letter': ['textarea[name="coverLetter"]', 'textarea[placeholder*="Cover"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'ziprecruiter': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Phone"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'monster': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'careerbuilder': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'simplyhired': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'angelist': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'stackoverflow': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            },
            'dice': {
                'first_name': ['input[name="firstName"]', 'input[placeholder*="First"]', 'input[id*="first"]'],
                'last_name': ['input[name="lastName"]', 'input[placeholder*="Last"]', 'input[id*="last"]'],
                'email': ['input[name="email"]', 'input[type="email"]', 'input[placeholder*="Email"]'],
                'phone': ['input[name="phone"]', 'input[type="tel"]', 'input[placeholder*="Phone"]'],
                'resume_upload': ['input[type="file"]', 'input[accept*="pdf"]', 'input[accept*="doc"]'],
                'submit_button': ['button[type="submit"]', 'input[type="submit"]', 'button:contains("Submit")']
            }
        }
    
    def _get_field_patterns(self) -> Dict:
        """Get common field patterns for auto-detection."""
        return {
            'first_name': ['first', 'fname', 'given', 'forename'],
            'last_name': ['last', 'lname', 'surname', 'family'],
            'email': ['email', 'e-mail', 'mail'],
            'phone': ['phone', 'telephone', 'mobile', 'cell', 'tel'],
            'address': ['address', 'street', 'addr'],
            'city': ['city', 'town', 'municipality'],
            'state': ['state', 'province', 'region'],
            'zip_code': ['zip', 'postal', 'postcode', 'zipcode'],
            'country': ['country', 'nation'],
            'resume_upload': ['resume', 'cv', 'file', 'upload', 'attachment'],
            'cover_letter': ['cover', 'letter', 'motivation', 'statement'],
            'submit_button': ['submit', 'apply', 'send', 'submit application']
        }
    
    def setup_driver(self):
        """Set up the web driver for automation."""
        if not SELENIUM_AVAILABLE:
            raise ImportError("Selenium not available")
        
        try:
            chrome_options = Options()
            
            if self.headless:
                chrome_options.add_argument("--headless")
            
            # Additional options for stability
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--window-size=1920,1080")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # User agent to avoid detection
            chrome_options.add_argument("--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.driver.implicitly_wait(5)
            
            logger.info("Web driver initialized successfully")
            
        except Exception as e:
            logger.error(f"Error setting up web driver: {e}")
            raise
    
    def auto_fill_form(self, job_url: str, platform: str = None) -> bool:
        """
        Automatically fill out a job application form.
        
        Args:
            job_url: URL of the job application page
            platform: Platform name for specific form handling
            
        Returns:
            bool: True if form was filled and submitted successfully
        """
        if not self.driver:
            self.setup_driver()
        
        try:
            logger.info(f"Starting auto-fill for: {job_url}")
            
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
            
            # Auto-fill the form
            self._fill_all_form_fields(platform)
            
            # Upload resume if field found
            self._upload_resume()
            
            # Submit the application
            return self._submit_application()
            
        except Exception as e:
            logger.error(f"Error auto-filling form: {e}")
            return False
    
    def _find_apply_button(self):
        """Find the apply button on the job page."""
        apply_button_selectors = [
            'button[data-testid="apply-button"]',
            'button:contains("Apply")',
            'a[href*="apply"]',
            'button[class*="apply"]',
            'input[value*="Apply"]',
            '.apply-button',
            '[data-testid="apply"]',
            'button[aria-label*="apply"]',
            'a[class*="apply"]',
            'button[onclick*="apply"]'
        ]
        
        for selector in apply_button_selectors:
            try:
                if 'contains' in selector:
                    # Handle text-based selectors
                    elements = self.driver.find_elements(By.TAG_NAME, "button")
                    for element in elements:
                        if "apply" in element.text.lower():
                            return element
                else:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element.is_displayed() and element.is_enabled():
                        return element
            except:
                continue
        
        return None
    
    def _fill_all_form_fields(self, platform: str = None):
        """Fill all form fields automatically."""
        logger.info("Auto-filling form fields...")
        
        # Get platform-specific mappings
        mappings = self.form_mappings.get(platform, {}) if platform else {}
        
        # Fill each field type
        self._fill_personal_info(mappings)
        self._fill_additional_fields(mappings)
        self._fill_dropdown_fields(mappings)
        self._fill_textarea_fields(mappings)
        
        # Auto-detect and fill unknown fields
        self._auto_detect_and_fill_fields()
    
    def _fill_personal_info(self, mappings: Dict):
        """Fill personal information fields."""
        personal_info = asdict(self.personal_details)
        
        # Map field names to form selectors
        field_mappings = {
            'first_name': personal_info['first_name'],
            'last_name': personal_info['last_name'],
            'email': personal_info['email'],
            'phone': personal_info['phone'],
            'address': personal_info['address'],
            'city': personal_info['city'],
            'state': personal_info['state'],
            'zip_code': personal_info['zip_code'],
            'country': personal_info['country']
        }
        
        for field_name, value in field_mappings.items():
            if value:  # Only fill if we have a value
                self._fill_field_by_name(field_name, value, mappings)
    
    def _fill_field_by_name(self, field_name: str, value: str, mappings: Dict):
        """Fill a specific field by name."""
        # Try platform-specific mappings first
        if field_name in mappings:
            for selector in mappings[field_name]:
                try:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element.is_displayed():
                        self._fill_element(element, value)
                        logger.debug(f"Filled {field_name} using selector: {selector}")
                        return
                except:
                    continue
        
        # Try generic field detection
        self._fill_field_by_pattern(field_name, value)
    
    def _fill_field_by_pattern(self, field_name: str, value: str):
        """Fill field by detecting patterns in names, IDs, placeholders, etc."""
        patterns = self.field_patterns.get(field_name, [])
        
        for pattern in patterns:
            # Try different selectors
            selectors = [
                f'input[name*="{pattern}"]',
                f'input[id*="{pattern}"]',
                f'input[placeholder*="{pattern}"]',
                f'input[aria-label*="{pattern}"]',
                f'textarea[name*="{pattern}"]',
                f'textarea[id*="{pattern}"]',
                f'textarea[placeholder*="{pattern}"]',
                f'select[name*="{pattern}"]',
                f'select[id*="{pattern}"]'
            ]
            
            for selector in selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        if element.is_displayed():
                            self._fill_element(element, value)
                            logger.debug(f"Filled {field_name} using pattern: {pattern}")
                            return
                except:
                    continue
    
    def _fill_element(self, element, value: str):
        """Fill a form element with a value."""
        try:
            # Clear existing value
            element.clear()
            
            # Handle different element types
            tag_name = element.tag_name.lower()
            
            if tag_name == 'select':
                # Handle dropdown
                select = Select(element)
                # Try to find option by text
                try:
                    select.select_by_visible_text(value)
                except:
                    # Try to find option by value
                    try:
                        select.select_by_value(value)
                    except:
                        # Select first option if exact match not found
                        if len(select.options) > 0:
                            select.select_by_index(0)
            else:
                # Handle input and textarea
                element.send_keys(value)
            
            time.sleep(0.5)  # Small delay for stability
            
        except Exception as e:
            logger.debug(f"Error filling element: {e}")
    
    def _fill_additional_fields(self, mappings: Dict):
        """Fill additional professional fields."""
        additional_fields = {
            'current_company': self.personal_details.current_company,
            'current_title': self.personal_details.current_title,
            'years_experience': self.personal_details.years_experience,
            'linkedin_url': self.personal_details.linkedin_url,
            'github_url': self.personal_details.github_url,
            'portfolio_url': self.personal_details.portfolio_url,
            'website': self.personal_details.website,
            'desired_salary': self.personal_details.desired_salary,
            'willing_to_relocate': self.personal_details.willing_to_relocate,
            'remote_preference': self.personal_details.remote_preference,
            'start_date': self.personal_details.start_date,
            'work_authorization': self.personal_details.work_authorization
        }
        
        for field_name, value in additional_fields.items():
            if value:
                self._fill_field_by_pattern(field_name, value)
    
    def _fill_dropdown_fields(self, mappings: Dict):
        """Fill dropdown/select fields."""
        # Common dropdown fields
        dropdown_fields = {
            'experience_level': ['entry', 'junior', 'mid', 'senior', 'lead', 'principal'],
            'education_level': ['high school', 'associate', 'bachelor', 'master', 'phd'],
            'job_type': ['full-time', 'part-time', 'contract', 'internship', 'temporary'],
            'remote_option': ['remote', 'hybrid', 'onsite', 'flexible']
        }
        
        for field_name, options in dropdown_fields.items():
            self._fill_field_by_pattern(field_name, options[0])  # Use first option as default
    
    def _fill_textarea_fields(self, mappings: Dict):
        """Fill textarea fields like cover letters, additional info, etc."""
        # Generate cover letter if needed
        cover_letter = self._generate_cover_letter()
        
        # Try to fill cover letter field
        if cover_letter:
            self._fill_field_by_pattern('cover_letter', cover_letter)
            self._fill_field_by_pattern('additional_info', cover_letter)
            self._fill_field_by_pattern('motivation', cover_letter)
    
    def _generate_cover_letter(self) -> str:
        """Generate a generic cover letter."""
        return f"""
Dear Hiring Manager,

I am writing to express my strong interest in this position. With {self.personal_details.years_experience} years of experience in {self.personal_details.field_of_study}, I believe I would be a valuable addition to your team.

My background includes expertise in {', '.join(self.personal_details.skills[:5])} and I am passionate about delivering high-quality solutions. I am particularly drawn to this opportunity because it aligns with my career goals and allows me to contribute to innovative projects.

I am available to start {self.personal_details.start_date} and am {self.personal_details.willing_to_relocate} to relocate if necessary. I would welcome the opportunity to discuss how my skills and experience can benefit your organization.

Thank you for considering my application. I look forward to hearing from you.

Best regards,
{self.personal_details.first_name} {self.personal_details.last_name}
        """.strip()
    
    def _auto_detect_and_fill_fields(self):
        """Auto-detect and fill fields that weren't caught by other methods."""
        logger.info("Auto-detecting additional fields...")
        
        # Find all input, textarea, and select elements
        form_elements = self.driver.find_elements(By.CSS_SELECTOR, 'input, textarea, select')
        
        for element in form_elements:
            try:
                if not element.is_displayed():
                    continue
                
                # Get element attributes
                name = element.get_attribute('name') or ''
                id_attr = element.get_attribute('id') or ''
                placeholder = element.get_attribute('placeholder') or ''
                aria_label = element.get_attribute('aria-label') or ''
                
                # Combine all attributes for analysis
                combined_text = f"{name} {id_attr} {placeholder} {aria_label}".lower()
                
                # Try to match with personal details
                for field_name, patterns in self.field_patterns.items():
                    for pattern in patterns:
                        if pattern in combined_text:
                            # Found a matching field
                            value = self._get_field_value(field_name)
                            if value:
                                self._fill_element(element, value)
                                logger.debug(f"Auto-detected and filled {field_name}")
                                break
                
            except Exception as e:
                logger.debug(f"Error processing element: {e}")
                continue
    
    def _get_field_value(self, field_name: str) -> str:
        """Get the value for a specific field from personal details."""
        field_mapping = {
            'first_name': self.personal_details.first_name,
            'last_name': self.personal_details.last_name,
            'email': self.personal_details.email,
            'phone': self.personal_details.phone,
            'address': self.personal_details.address,
            'city': self.personal_details.city,
            'state': self.personal_details.state,
            'zip_code': self.personal_details.zip_code,
            'country': self.personal_details.country,
            'current_company': self.personal_details.current_company,
            'current_title': self.personal_details.current_title,
            'years_experience': self.personal_details.years_experience,
            'linkedin_url': self.personal_details.linkedin_url,
            'github_url': self.personal_details.github_url,
            'portfolio_url': self.personal_details.portfolio_url,
            'website': self.personal_details.website,
            'desired_salary': self.personal_details.desired_salary,
            'willing_to_relocate': self.personal_details.willing_to_relocate,
            'remote_preference': self.personal_details.remote_preference,
            'start_date': self.personal_details.start_date,
            'work_authorization': self.personal_details.work_authorization
        }
        
        return field_mapping.get(field_name, '')
    
    def _upload_resume(self):
        """Upload resume file if upload field is found."""
        resume_path = "resume.pdf"  # Default resume path
        
        if not os.path.exists(resume_path):
            logger.warning(f"Resume file not found: {resume_path}")
            return
        
        # Try to find file upload field
        upload_selectors = [
            'input[type="file"]',
            'input[accept*="pdf"]',
            'input[accept*="doc"]',
            'input[class*="upload"]',
            'input[class*="file"]'
        ]
        
        for selector in upload_selectors:
            try:
                file_input = self.driver.find_element(By.CSS_SELECTOR, selector)
                if file_input.is_displayed():
                    file_input.send_keys(os.path.abspath(resume_path))
                    logger.info(f"Resume uploaded: {resume_path}")
                    time.sleep(2)  # Wait for upload
                    return
            except:
                continue
        
        logger.info("No file upload field found")
    
    def _submit_application(self) -> bool:
        """Submit the application form."""
        try:
            # Look for submit button
            submit_selectors = [
                'button[type="submit"]',
                'input[type="submit"]',
                'button:contains("Submit")',
                'button:contains("Apply")',
                'button:contains("Send")',
                'button[class*="submit"]',
                'button[class*="apply"]',
                'button[class*="send"]'
            ]
            
            for selector in submit_selectors:
                try:
                    if 'contains' in selector:
                        # Handle text-based selectors
                        elements = self.driver.find_elements(By.TAG_NAME, "button")
                        for element in elements:
                            if any(word in element.text.lower() for word in ['submit', 'apply', 'send']):
                                if element.is_enabled():
                                    element.click()
                                    logger.info("Application submitted using text-based selector")
                                    time.sleep(5)
                                    return True
                    else:
                        submit_button = self.driver.find_element(By.CSS_SELECTOR, selector)
                        if submit_button.is_displayed() and submit_button.is_enabled():
                            submit_button.click()
                            logger.info("Application submitted using CSS selector")
                            time.sleep(5)
                            return True
                except:
                    continue
            
            # Fallback: look for any clickable button
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            for button in buttons:
                if button.is_displayed() and button.is_enabled():
                    button_text = button.text.lower()
                    if any(word in button_text for word in ['submit', 'apply', 'send', 'complete']):
                        button.click()
                        logger.info("Application submitted using fallback method")
                        time.sleep(5)
                        return True
            
            logger.warning("No submit button found")
            return False
            
        except Exception as e:
            logger.error(f"Error submitting application: {e}")
            return False
    
    def close(self):
        """Close the web driver."""
        if self.driver:
            self.driver.quit()
            logger.info("Web driver closed")


class PersonalDetailsManager:
    """Manages personal details storage and editing."""
    
    def __init__(self, file_path: str = "personal_details.json"):
        self.file_path = file_path
        self.personal_details = PersonalDetails()
        self.load_details()
    
    def load_details(self):
        """Load personal details from file."""
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # Update personal details with loaded data
                    for key, value in data.items():
                        if hasattr(self.personal_details, key):
                            setattr(self.personal_details, key, value)
                logger.info(f"Personal details loaded from {self.file_path}")
        except Exception as e:
            logger.error(f"Error loading personal details: {e}")
    
    def save_details(self):
        """Save personal details to file."""
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(asdict(self.personal_details), f, indent=2, ensure_ascii=False)
            logger.info(f"Personal details saved to {self.file_path}")
        except Exception as e:
            logger.error(f"Error saving personal details: {e}")
    
    def update_details(self, **kwargs):
        """Update personal details."""
        for key, value in kwargs.items():
            if hasattr(self.personal_details, key):
                setattr(self.personal_details, key, value)
        
        self.save_details()
    
    def get_details(self) -> PersonalDetails:
        """Get current personal details."""
        return self.personal_details


def main():
    """Example usage of the complete automation system."""
    print("🚀 Complete Job Application Automation System")
    print("=" * 60)
    
    # Initialize personal details manager
    details_manager = PersonalDetailsManager()
    
    # Example: Update personal details
    details_manager.update_details(
        first_name="John",
        last_name="Doe",
        email="john.doe@example.com",
        phone="(555) 123-4567",
        current_company="TechCorp",
        current_title="Software Developer",
        years_experience="3",
        linkedin_url="linkedin.com/in/johndoe",
        github_url="github.com/johndoe",
        skills=["Python", "JavaScript", "React", "Django", "SQL"],
        field_of_study="Computer Science",
        university="University of Technology",
        graduation_year="2021"
    )
    
    # Get personal details
    personal_details = details_manager.get_details()
    
    print(f"Personal details loaded for: {personal_details.first_name} {personal_details.last_name}")
    print(f"Email: {personal_details.email}")
    print(f"Skills: {', '.join(personal_details.skills)}")
    print()
    
    # Initialize automator
    automator = JobPortalAutomator(personal_details, headless=False)
    
    # Example job URLs to apply to
    example_jobs = [
        "https://example.com/job1",
        "https://example.com/job2"
    ]
    
    print("Ready to auto-apply to jobs!")
    print("The system will:")
    print("1. Store all your personal details")
    print("2. Auto-fill every form field")
    print("3. Upload your resume automatically")
    print("4. Submit applications without manual work")
    print("5. Work on 20+ job platforms")
    
    # Note: In real usage, you would get job URLs from the scraper
    # and then auto-apply to each one
    
    automator.close()


if __name__ == "__main__":
    main() 