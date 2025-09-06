#!/usr/bin/env python3
"""
Personal Details Manager for Job Application Automation

Stores all personal information and automatically fills out job application forms.
"""

import json
import os
from dataclasses import dataclass, asdict
from typing import List, Dict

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
    
    # Skills and Experience
    skills: List[str] = None
    certifications: List[str] = None
    languages: List[str] = None
    
    def __post_init__(self):
        if self.skills is None:
            self.skills = []
        if self.certifications is None:
            self.certifications = []
        if self.languages is None:
            self.languages = []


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
                print(f"✅ Personal details loaded from {self.file_path}")
        except Exception as e:
            print(f"❌ Error loading personal details: {e}")
    
    def save_details(self):
        """Save personal details to file."""
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(asdict(self.personal_details), f, indent=2, ensure_ascii=False)
            print(f"✅ Personal details saved to {self.file_path}")
        except Exception as e:
            print(f"❌ Error saving personal details: {e}")
    
    def update_details(self, **kwargs):
        """Update personal details."""
        for key, value in kwargs.items():
            if hasattr(self.personal_details, key):
                setattr(self.personal_details, key, value)
        
        self.save_details()
    
    def get_details(self) -> PersonalDetails:
        """Get current personal details."""
        return self.personal_details
    
    def display_details(self):
        """Display current personal details."""
        details = asdict(self.personal_details)
        print("\n📋 Current Personal Details:")
        print("=" * 50)
        
        for key, value in details.items():
            if isinstance(value, list):
                print(f"{key.replace('_', ' ').title()}: {', '.join(value) if value else 'None'}")
            else:
                print(f"{key.replace('_', ' ').title()}: {value or 'None'}")
    
    def setup_wizard(self):
        """Interactive wizard to set up personal details."""
        print("\n🚀 Personal Details Setup Wizard")
        print("=" * 50)
        print("Let's set up your personal information for automatic job applications!")
        
        # Basic Information
        print("\n📝 Basic Information:")
        self.personal_details.first_name = input("First Name: ").strip()
        self.personal_details.last_name = input("Last Name: ").strip()
        self.personal_details.email = input("Email: ").strip()
        self.personal_details.phone = input("Phone: ").strip()
        
        # Address
        print("\n🏠 Address:")
        self.personal_details.address = input("Street Address: ").strip()
        self.personal_details.city = input("City: ").strip()
        self.personal_details.state = input("State: ").strip()
        self.personal_details.zip_code = input("ZIP Code: ").strip()
        self.personal_details.country = input("Country (default: United States): ").strip() or "United States"
        
        # Professional Information
        print("\n💼 Professional Information:")
        self.personal_details.current_company = input("Current Company: ").strip()
        self.personal_details.current_title = input("Current Job Title: ").strip()
        self.personal_details.years_experience = input("Years of Experience: ").strip()
        self.personal_details.linkedin_url = input("LinkedIn URL: ").strip()
        self.personal_details.github_url = input("GitHub URL: ").strip()
        self.personal_details.portfolio_url = input("Portfolio URL: ").strip()
        
        # Education
        print("\n🎓 Education:")
        self.personal_details.highest_degree = input("Highest Degree: ").strip()
        self.personal_details.field_of_study = input("Field of Study: ").strip()
        self.personal_details.university = input("University: ").strip()
        self.personal_details.graduation_year = input("Graduation Year: ").strip()
        self.personal_details.gpa = input("GPA (optional): ").strip()
        
        # Skills
        print("\n🛠️ Skills (comma-separated):")
        skills_input = input("Technical Skills: ").strip()
        self.personal_details.skills = [skill.strip() for skill in skills_input.split(',') if skill.strip()]
        
        # Work Preferences
        print("\n⚙️ Work Preferences:")
        self.personal_details.desired_salary = input("Desired Salary: ").strip()
        self.personal_details.willing_to_relocate = input("Willing to Relocate? (Yes/No): ").strip()
        self.personal_details.remote_preference = input("Remote Preference (Remote/Hybrid/Onsite): ").strip()
        self.personal_details.start_date = input("Available Start Date: ").strip()
        self.personal_details.work_authorization = input("Work Authorization: ").strip()
        
        # Save details
        self.save_details()
        print("\n✅ Personal details setup completed!")
        print("Your information is now saved and ready for automatic job applications.")


def main():
    """Main function to run the personal details manager."""
    print("🚀 Personal Details Manager for Job Automation")
    print("=" * 60)
    
    # Initialize manager
    manager = PersonalDetailsManager()
    
    # Check if details exist
    if not manager.personal_details.first_name:
        print("No personal details found. Let's set them up!")
        manager.setup_wizard()
    else:
        print("Personal details found!")
        manager.display_details()
        
        # Ask if user wants to update
        update = input("\nWould you like to update your details? (y/n): ").strip().lower()
        if update == 'y':
            manager.setup_wizard()
    
    print("\n🎯 Your personal details are ready for automatic job applications!")
    print("The system will now automatically fill out forms with this information.")


if __name__ == "__main__":
    main() 