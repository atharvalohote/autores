#!/usr/bin/env python3
"""
Simple Job System Runner

Run this to start the complete job hunting system.
"""

import json
import os
import webbrowser
from datetime import datetime

def main():
    print("🚀 Starting Job System...")
    
    # Check if personal details exist
    if not os.path.exists('personal_details.json'):
        print("❌ personal_details.json not found!")
        print("Please create it with your details first.")
        return
    
    # Load personal details
    try:
        with open('personal_details.json', 'r') as f:
            details = json.load(f)
        print(f"✅ Loaded details for {details['first_name']} {details['last_name']}")
    except:
        print("❌ Error loading personal details")
        return
    
    # Simple menu
    while True:
        print("\n" + "="*50)
        print("🎯 JOB SYSTEM MENU")
        print("="*50)
        print("1. Generate Resume")
        print("2. Search Jobs (Naukri)")
        print("3. Search Jobs (Indeed)")
        print("4. View Personal Details")
        print("5. Exit")
        
        choice = input("\nChoose (1-5): ").strip()
        
        if choice == '1':
            # Generate simple resume
            print("\n📝 Generating resume...")
            resume_html = f"""
<!DOCTYPE html>
<html>
<head><title>{details['first_name']} {details['last_name']} - Resume</title>
<style>
body {{ font-family: Arial; margin: 40px; }}
.header {{ text-align: center; background: #2c3e50; color: white; padding: 20px; }}
.section {{ margin: 20px 0; }}
.skill {{ background: #3498db; color: white; padding: 5px 10px; margin: 5px; display: inline-block; border-radius: 15px; }}
</style>
</head>
<body>
    <div class="header">
        <h1>{details['first_name']} {details['last_name']}</h1>
        <p>{details['current_title']}</p>
        <p>{details['email']} | {details['phone']} | {details['city']}</p>
    </div>
    
    <div class="section">
        <h2>Summary</h2>
        <p>Experienced {details['current_title']} with {details['years_experience']} years in {details['field_of_study']}.</p>
    </div>
    
    <div class="section">
        <h2>Skills</h2>
        {''.join([f'<span class="skill">{skill}</span>' for skill in details['skills']])}
    </div>
    
    <div class="section">
        <h2>Education</h2>
        <p><strong>{details['highest_degree']} in {details['field_of_study']}</strong></p>
        <p>{details['university']} - {details['graduation_year']}</p>
    </div>
</body>
</html>
"""
            
            # Save resume
            os.makedirs('resumes', exist_ok=True)
            filename = f"resumes/resume_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
            with open(filename, 'w') as f:
                f.write(resume_html)
            
            print(f"✅ Resume saved: {filename}")
            
            # Open in browser
            if input("Open in browser? (y/n): ").lower() == 'y':
                webbrowser.open(f'file://{os.path.abspath(filename)}')
        
        elif choice == '2':
            # Naukri search
            keywords = input("Enter job keywords: ").strip() or "python developer"
            location = input("Enter location: ").strip() or details['city']
            
            url = f"https://www.naukri.com/{keywords.replace(' ', '-')}-jobs-in-{location.replace(' ', '-')}"
            print(f"🔗 Opening Naukri: {url}")
            webbrowser.open(url)
        
        elif choice == '3':
            # Indeed search
            keywords = input("Enter job keywords: ").strip() or "python developer"
            location = input("Enter location: ").strip() or details['city']
            
            url = f"https://in.indeed.com/jobs?q={keywords.replace(' ', '+')}&l={location.replace(' ', '+')}"
            print(f"🔗 Opening Indeed: {url}")
            webbrowser.open(url)
        
        elif choice == '4':
            print("\n👤 Personal Details:")
            for key, value in details.items():
                print(f"{key}: {value}")
        
        elif choice == '5':
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()


