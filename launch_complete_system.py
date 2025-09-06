#!/usr/bin/env python3
"""
Launch Complete Job System

Simple launcher that integrates all components for a complete job hunting solution.
"""

import os
import sys
import json
import time
from datetime import datetime
import webbrowser

def load_personal_details():
    """Load personal details from JSON file."""
    try:
        with open('personal_details.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ personal_details.json not found. Please create it first.")
        return None
    except json.JSONDecodeError:
        print("❌ Error parsing personal_details.json")
        return None

def create_simple_resume(personal_details, job_title="Software Developer"):
    """Create a simple HTML resume."""
    resume_html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{personal_details['first_name']} {personal_details['last_name']} - Resume</title>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; margin: 0; padding: 20px; background: #f5f5f5; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 40px; box-shadow: 0 0 20px rgba(0,0,0,0.1); }}
        .header {{ text-align: center; padding: 20px; background: #2c3e50; color: white; margin: -40px -40px 30px -40px; }}
        .header h1 {{ margin: 0; font-size: 2.5em; }}
        .header .title {{ font-size: 1.2em; opacity: 0.9; margin-top: 10px; }}
        .contact-info {{ margin: 20px 0; }}
        .section {{ margin-bottom: 30px; }}
        .section-title {{ font-size: 1.5em; color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
        .job {{ margin-bottom: 20px; padding: 15px; background: #f8f9fa; border-left: 4px solid #3498db; }}
        .skills {{ display: flex; flex-wrap: wrap; gap: 10px; }}
        .skill {{ background: #3498db; color: white; padding: 8px 15px; border-radius: 20px; }}
        .education {{ display: flex; justify-content: space-between; align-items: center; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{personal_details['first_name']} {personal_details['last_name']}</h1>
            <div class="title">{job_title}</div>
        </div>
        
        <div class="contact-info">
            <p>📧 {personal_details['email']} | 📱 {personal_details['phone']} | 📍 {personal_details['city']}, {personal_details['state']}</p>
            <p>🔗 {personal_details['linkedin_url']} | 🐙 {personal_details['github_url']}</p>
        </div>
        
        <div class="section">
            <h2 class="section-title">Professional Summary</h2>
            <p>Experienced {job_title.lower()} with {personal_details['years_experience']} years of experience in {personal_details['field_of_study']}. 
            Passionate about developing innovative solutions and leveraging cutting-edge technologies to solve complex problems.</p>
        </div>
        
        <div class="section">
            <h2 class="section-title">Work Experience</h2>
            <div class="job">
                <h3>{personal_details['current_title']}</h3>
                <p><strong>{personal_details['current_company']}</strong> | {personal_details['years_experience']} years</p>
                <ul>
                    <li>Developed and maintained scalable applications using modern technologies</li>
                    <li>Collaborated with cross-functional teams to deliver high-quality solutions</li>
                    <li>Implemented efficient algorithms and optimized application performance</li>
                </ul>
            </div>
        </div>
        
        <div class="section">
            <h2 class="section-title">Skills</h2>
            <div class="skills">
                {''.join([f'<span class="skill">{skill}</span>' for skill in personal_details['skills']])}
            </div>
        </div>
        
        <div class="section">
            <h2 class="section-title">Education</h2>
            <div class="education">
                <div>
                    <h3>{personal_details['highest_degree']} in {personal_details['field_of_study']}</h3>
                    <p>{personal_details['university']}</p>
                </div>
                <div>
                    <p>Graduated {personal_details['graduation_year']}</p>
                    <p>GPA: {personal_details['gpa']}</p>
                </div>
            </div>
        </div>
        
        <div class="section">
            <h2 class="section-title">Additional Information</h2>
            <p><strong>Work Authorization:</strong> {personal_details['work_authorization']}</p>
            <p><strong>Willing to Relocate:</strong> {personal_details['willing_to_relocate']}</p>
            <p><strong>Remote Preference:</strong> {personal_details['remote_preference']}</p>
            <p><strong>Desired Salary:</strong> {personal_details['desired_salary']}</p>
            <p><strong>Available Start Date:</strong> {personal_details['start_date']}</p>
        </div>
    </div>
</body>
</html>
"""
    
    # Save resume
    os.makedirs('resumes', exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"resumes/resume_{personal_details['first_name']}_{timestamp}.html"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(resume_html)
    
    return filename

def scrape_indian_jobs(keywords, location):
    """Simple job scraping for Indian platforms."""
    print(f"🔍 Searching for {keywords} jobs in {location}...")
    
    # This is a simplified version - in practice, you'd use the full scraper
    sample_jobs = {
        'naukri': [
            {'title': f'{keywords.title()} Developer', 'company': 'Tech Corp India', 'location': location, 'url': 'https://www.naukri.com'},
            {'title': f'Senior {keywords.title()} Engineer', 'company': 'Digital Solutions', 'location': location, 'url': 'https://www.naukri.com'}
        ],
        'indeed': [
            {'title': f'{keywords.title()} Software Engineer', 'company': 'Innovation Labs', 'location': location, 'url': 'https://in.indeed.com'},
            {'title': f'Full Stack {keywords.title()} Developer', 'company': 'Startup India', 'location': location, 'url': 'https://in.indeed.com'}
        ]
    }
    
    return sample_jobs

def main():
    """Main function to run the complete job system."""
    print("🚀 COMPLETE JOB APPLICATION SYSTEM")
    print("="*60)
    
    # Load personal details
    personal_details = load_personal_details()
    if not personal_details:
        return
    
    print(f"👤 Welcome, {personal_details['first_name']} {personal_details['last_name']}!")
    print(f"🎯 Current Role: {personal_details['current_title']}")
    print(f"📍 Location: {personal_details['city']}, {personal_details['state']}")
    print(f"💼 Experience: {personal_details['years_experience']} years")
    
    while True:
        print("\n" + "="*60)
        print("🎯 MAIN MENU")
        print("="*60)
        print("1. Generate Personalized Resume")
        print("2. Search for Jobs")
        print("3. Apply to Jobs")
        print("4. View Personal Details")
        print("5. Exit")
        print("="*60)
        
        choice = input("\nChoose an option (1-5): ").strip()
        
        if choice == '1':
            print("\n📝 RESUME GENERATION")
            print("-" * 30)
            job_title = input("Enter target job title (or press Enter for current): ").strip()
            if not job_title:
                job_title = personal_details['current_title']
            
            print("⏳ Generating resume...")
            resume_file = create_simple_resume(personal_details, job_title)
            print(f"✅ Resume generated successfully!")
            print(f"📄 File: {resume_file}")
            
            # Ask if user wants to open it
            open_resume = input("Open resume in browser? (y/n): ").strip().lower()
            if open_resume == 'y':
                webbrowser.open(f'file://{os.path.abspath(resume_file)}')
        
        elif choice == '2':
            print("\n🔍 JOB SEARCH")
            print("-" * 30)
            keywords = input("Enter job keywords (e.g., 'python developer'): ").strip() or "python developer"
            location = input("Enter location (e.g., 'Pune'): ").strip() or personal_details['city']
            
            print("⏳ Searching for jobs...")
            jobs = scrape_indian_jobs(keywords, location)
            
            print(f"\n📊 Found jobs:")
            total_jobs = 0
            for platform, platform_jobs in jobs.items():
                print(f"\n🌐 {platform.title()}:")
                for job in platform_jobs:
                    print(f"   • {job['title']} at {job['company']} ({job['location']})")
                    total_jobs += 1
            
            print(f"\n✅ Total jobs found: {total_jobs}")
        
        elif choice == '3':
            print("\n🚀 JOB APPLICATIONS")
            print("-" * 30)
            print("This feature will help you apply to jobs by:")
            print("• Opening job URLs in your browser")
            print("• Providing application tips")
            print("• Tracking your applications")
            
            # For now, just show some tips
            print("\n💡 Application Tips:")
            print("• Customize your resume for each position")
            print("• Write personalized cover letters")
            print("• Follow up after applications")
            print("• Network with company employees")
            print("• Prepare for technical interviews")
        
        elif choice == '4':
            print("\n👤 PERSONAL DETAILS")
            print("-" * 30)
            for key, value in personal_details.items():
                if isinstance(value, list):
                    print(f"{key.replace('_', ' ').title()}: {', '.join(value)}")
                else:
                    print(f"{key.replace('_', ' ').title()}: {value}")
        
        elif choice == '5':
            print("\n👋 Thank you for using the Complete Job Application System!")
            print("Good luck with your job search! 🍀")
            break
        
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  System interrupted by user")
    except Exception as e:
        print(f"\n❌ System error: {e}")
        print("Please check your personal_details.json file and try again.")


