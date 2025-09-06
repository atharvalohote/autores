#!/usr/bin/env python3
"""
Personalized Resume Generator

Creates professional, tailored resumes based on personal details and job requirements.
"""

import json
import os
import random
from datetime import datetime
from typing import Dict, List, Optional


class PersonalizedResumeGenerator:
    """Generate personalized resumes based on job requirements and personal details."""
    
    def __init__(self, personal_details_file: str = "personal_details.json"):
        """Initialize the resume generator with personal details."""
        self.personal_details = self._load_personal_details(personal_details_file)
        self.resume_templates = self._load_resume_templates()
    
    def _load_personal_details(self, filename: str) -> Dict:
        """Load personal details from JSON file."""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Personal details file {filename} not found. Using default template.")
            return self._get_default_personal_details()
        except json.JSONDecodeError:
            print(f"Error parsing {filename}. Using default template.")
            return self._get_default_personal_details()
    
    def _get_default_personal_details(self) -> Dict:
        """Get default personal details template."""
        return {
            "first_name": "Your",
            "last_name": "Name",
            "email": "your.email@example.com",
            "phone": "Your Phone",
            "address": "Your Address",
            "city": "Your City",
            "state": "Your State",
            "zip_code": "Your ZIP",
            "country": "Your Country",
            "current_company": "Current Company",
            "current_title": "Current Title",
            "years_experience": "0",
            "linkedin_url": "Your LinkedIn",
            "github_url": "Your GitHub",
            "portfolio_url": "Your Portfolio",
            "highest_degree": "Your Degree",
            "field_of_study": "Your Field",
            "university": "Your University",
            "graduation_year": "Your Year",
            "gpa": "Your GPA",
            "desired_salary": "Your Salary",
            "willing_to_relocate": "Yes/No",
            "remote_preference": "Remote/On-site",
            "start_date": "Immediate",
            "work_authorization": "Yes/No",
            "skills": ["Skill 1", "Skill 2", "Skill 3"],
            "certifications": [],
            "languages": ["English"]
        }
    
    def _load_resume_templates(self) -> Dict:
        """Load resume templates."""
        return {
            'modern': self._get_modern_template(),
            'professional': self._get_professional_template(),
            'creative': self._get_creative_template(),
            'minimal': self._get_minimal_template()
        }
    
    def _get_modern_template(self) -> str:
        """Get modern resume template."""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{first_name} {last_name} - Resume</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 800px; margin: 0 auto; padding: 20px; background: white; }
        .header { text-align: center; padding: 40px 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 10px; margin-bottom: 30px; }
        .header h1 { font-size: 2.5em; margin-bottom: 10px; font-weight: 300; }
        .header .title { font-size: 1.3em; opacity: 0.9; margin-bottom: 15px; }
        .contact-info { display: flex; justify-content: center; gap: 20px; flex-wrap: wrap; }
        .contact-item { display: flex; align-items: center; gap: 8px; }
        .section { margin-bottom: 30px; }
        .section-title { font-size: 1.5em; color: #667eea; border-bottom: 2px solid #667eea; padding-bottom: 10px; margin-bottom: 20px; }
        .job { margin-bottom: 25px; padding: 20px; background: #f8f9fa; border-radius: 8px; border-left: 4px solid #667eea; }
        .job-title { font-size: 1.2em; font-weight: 600; color: #667eea; margin-bottom: 5px; }
        .job-company { font-weight: 500; color: #555; margin-bottom: 5px; }
        .job-duration { color: #777; font-size: 0.9em; margin-bottom: 10px; }
        .skills-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px; }
        .skill-item { background: #667eea; color: white; padding: 8px 15px; border-radius: 20px; text-align: center; font-size: 0.9em; }
        .education-item { display: flex; justify-content: space-between; align-items: center; padding: 15px 0; border-bottom: 1px solid #eee; }
        .education-left h3 { color: #667eea; margin-bottom: 5px; }
        .education-right { text-align: right; color: #777; }
        .summary { font-size: 1.1em; line-height: 1.8; color: #555; }
        @media print { body { background: white; } .container { box-shadow: none; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{first_name} {last_name}</h1>
            <div class="title">{current_title}</div>
            <div class="contact-info">
                <div class="contact-item">📧 {email}</div>
                <div class="contact-item">📱 {phone}</div>
                <div class="contact-item">📍 {city}, {state}</div>
                <div class="contact-item">🔗 {linkedin_url}</div>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Professional Summary</h2>
            <p class="summary">
                {summary}
            </p>
        </div>

        <div class="section">
            <h2 class="section-title">Work Experience</h2>
            <div class="job">
                <div class="job-title">{current_title}</div>
                <div class="job-company">{current_company}</div>
                <div class="job-duration">{years_experience} years of experience</div>
                <ul>
                    {experience_bullets}
                </ul>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Skills</h2>
            <div class="skills-grid">
                {skills_html}
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Education</h2>
            <div class="education-item">
                <div class="education-left">
                    <h3>{highest_degree} in {field_of_study}</h3>
                    <p>{university}</p>
                </div>
                <div class="education-right">
                    <p>Graduated {graduation_year}</p>
                    <p>GPA: {gpa}</p>
                </div>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Additional Information</h2>
            <p><strong>Work Authorization:</strong> {work_authorization}</p>
            <p><strong>Willing to Relocate:</strong> {willing_to_relocate}</p>
            <p><strong>Remote Preference:</strong> {remote_preference}</p>
            <p><strong>Desired Salary:</strong> {desired_salary}</p>
            <p><strong>Available Start Date:</strong> {start_date}</p>
        </div>
    </div>
</body>
</html>
"""
    
    def _get_professional_template(self) -> str:
        """Get professional resume template."""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{first_name} {last_name} - Professional Resume</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Times New Roman', serif; line-height: 1.5; color: #000; background: #f5f5f5; }
        .container { max-width: 850px; margin: 20px auto; background: white; box-shadow: 0 0 20px rgba(0,0,0,0.1); }
        .header { padding: 30px; border-bottom: 3px solid #2c3e50; text-align: center; }
        .header h1 { font-size: 2.8em; font-weight: bold; color: #2c3e50; margin-bottom: 10px; }
        .header .title { font-size: 1.4em; color: #34495e; margin-bottom: 15px; font-style: italic; }
        .contact-info { display: flex; justify-content: center; gap: 25px; flex-wrap: wrap; font-size: 1.1em; }
        .section { padding: 25px 30px; border-bottom: 1px solid #ecf0f1; }
        .section:last-child { border-bottom: none; }
        .section-title { font-size: 1.6em; color: #2c3e50; margin-bottom: 20px; font-weight: bold; text-transform: uppercase; letter-spacing: 1px; }
        .job { margin-bottom: 20px; }
        .job-header { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px; }
        .job-title { font-size: 1.3em; font-weight: bold; color: #2c3e50; }
        .job-company { font-size: 1.1em; color: #34495e; font-weight: 500; }
        .job-duration { font-size: 1em; color: #7f8c8d; }
        .skills-list { display: flex; flex-wrap: wrap; gap: 10px; }
        .skill-item { background: #ecf0f1; padding: 8px 15px; border-radius: 5px; font-size: 0.95em; }
        .education-item { display: flex; justify-content: space-between; align-items: center; }
        .education-left h3 { color: #2c3e50; margin-bottom: 5px; }
        .summary { font-size: 1.1em; line-height: 1.7; text-align: justify; }
        @media print { body { background: white; } .container { box-shadow: none; margin: 0; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{first_name} {last_name}</h1>
            <div class="title">{current_title}</div>
            <div class="contact-info">
                <span>📧 {email}</span>
                <span>📱 {phone}</span>
                <span>📍 {city}, {state}</span>
                <span>🔗 {linkedin_url}</span>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Professional Summary</h2>
            <p class="summary">{summary}</p>
        </div>

        <div class="section">
            <h2 class="section-title">Professional Experience</h2>
            <div class="job">
                <div class="job-header">
                    <div>
                        <div class="job-title">{current_title}</div>
                        <div class="job-company">{current_company}</div>
                    </div>
                    <div class="job-duration">{years_experience} years</div>
                </div>
                <ul>
                    {experience_bullets}
                </ul>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Technical Skills</h2>
            <div class="skills-list">
                {skills_html}
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Education</h2>
            <div class="education-item">
                <div class="education-left">
                    <h3>{highest_degree} in {field_of_study}</h3>
                    <p>{university}</p>
                </div>
                <div class="job-duration">
                    <p>Graduated {graduation_year}</p>
                    <p>GPA: {gpa}</p>
                </div>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Additional Details</h2>
            <p><strong>Work Authorization:</strong> {work_authorization}</p>
            <p><strong>Relocation:</strong> {willing_to_relocate}</p>
            <p><strong>Work Mode:</strong> {remote_preference}</p>
            <p><strong>Salary Expectation:</strong> {desired_salary}</p>
            <p><strong>Availability:</strong> {start_date}</p>
        </div>
    </div>
</body>
</html>
"""
    
    def _get_creative_template(self) -> str:
        """Get creative resume template."""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{first_name} {last_name} - Creative Resume</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Arial', sans-serif; line-height: 1.6; color: #2c3e50; background: linear-gradient(45deg, #667eea, #764ba2); }
        .container { max-width: 900px; margin: 30px auto; background: white; border-radius: 20px; overflow: hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.3); }
        .header { background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 50px 40px; text-align: center; position: relative; }
        .header::before { content: ''; position: absolute; top: 0; left: 0; right: 0; bottom: 0; background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="20" cy="20" r="2" fill="rgba(255,255,255,0.1)"/><circle cx="80" cy="40" r="1" fill="rgba(255,255,255,0.1)"/><circle cx="40" cy="80" r="1.5" fill="rgba(255,255,255,0.1)"/></svg>'); }
        .header h1 { font-size: 3em; margin-bottom: 15px; font-weight: 300; position: relative; z-index: 1; }
        .header .title { font-size: 1.5em; opacity: 0.9; margin-bottom: 25px; position: relative; z-index: 1; }
        .contact-info { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-top: 30px; }
        .contact-item { background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; backdrop-filter: blur(10px); }
        .section { padding: 40px; border-bottom: 1px solid #ecf0f1; }
        .section:last-child { border-bottom: none; }
        .section-title { font-size: 1.8em; color: #667eea; margin-bottom: 25px; font-weight: 600; display: flex; align-items: center; }
        .section-title::before { content: '✦'; margin-right: 15px; color: #764ba2; }
        .job { background: #f8f9fa; padding: 25px; border-radius: 15px; margin-bottom: 20px; border-left: 5px solid #667eea; }
        .job-title { font-size: 1.4em; color: #667eea; margin-bottom: 8px; font-weight: 600; }
        .job-company { font-size: 1.1em; color: #34495e; margin-bottom: 8px; }
        .skills-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 15px; }
        .skill-item { background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 12px 20px; border-radius: 25px; text-align: center; font-weight: 500; transition: transform 0.3s; }
        .skill-item:hover { transform: translateY(-2px); }
        .summary { font-size: 1.2em; line-height: 1.8; color: #555; background: #f8f9fa; padding: 25px; border-radius: 15px; }
        @media print { body { background: white; } .container { box-shadow: none; border-radius: 0; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{first_name} {last_name}</h1>
            <div class="title">{current_title}</div>
            <div class="contact-info">
                <div class="contact-item">📧 {email}</div>
                <div class="contact-item">📱 {phone}</div>
                <div class="contact-item">📍 {city}, {state}</div>
                <div class="contact-item">🔗 {linkedin_url}</div>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">About Me</h2>
            <p class="summary">{summary}</p>
        </div>

        <div class="section">
            <h2 class="section-title">Experience</h2>
            <div class="job">
                <div class="job-title">{current_title}</div>
                <div class="job-company">{current_company}</div>
                <div style="color: #7f8c8d; margin-bottom: 15px;">{years_experience} years of experience</div>
                <ul style="padding-left: 20px;">
                    {experience_bullets}
                </ul>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Skills & Expertise</h2>
            <div class="skills-grid">
                {skills_html}
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Education</h2>
            <div style="background: #f8f9fa; padding: 25px; border-radius: 15px;">
                <h3 style="color: #667eea; margin-bottom: 10px;">{highest_degree} in {field_of_study}</h3>
                <p style="color: #34495e; margin-bottom: 5px;">{university}</p>
                <p style="color: #7f8c8d;">Graduated {graduation_year} • GPA: {gpa}</p>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Preferences</h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px;">
                <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                    <strong>Work Authorization:</strong> {work_authorization}
                </div>
                <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                    <strong>Relocation:</strong> {willing_to_relocate}
                </div>
                <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                    <strong>Work Mode:</strong> {remote_preference}
                </div>
                <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                    <strong>Salary:</strong> {desired_salary}
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""
    
    def _get_minimal_template(self) -> str:
        """Get minimal resume template."""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{first_name} {last_name} - Resume</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; background: #fafafa; }
        .container { max-width: 700px; margin: 40px auto; background: white; padding: 60px; box-shadow: 0 2px 20px rgba(0,0,0,0.1); }
        .header { text-align: center; margin-bottom: 50px; }
        .header h1 { font-size: 2.5em; font-weight: 300; color: #000; margin-bottom: 10px; letter-spacing: -1px; }
        .header .title { font-size: 1.2em; color: #666; margin-bottom: 20px; }
        .contact-info { display: flex; justify-content: center; gap: 30px; flex-wrap: wrap; font-size: 0.9em; color: #666; }
        .section { margin-bottom: 40px; }
        .section-title { font-size: 1.3em; font-weight: 500; color: #000; margin-bottom: 20px; text-transform: uppercase; letter-spacing: 1px; }
        .job { margin-bottom: 30px; }
        .job-title { font-size: 1.1em; font-weight: 500; color: #000; margin-bottom: 5px; }
        .job-company { font-size: 0.9em; color: #666; margin-bottom: 5px; }
        .job-duration { font-size: 0.8em; color: #999; margin-bottom: 15px; }
        .skills-list { display: flex; flex-wrap: wrap; gap: 8px; }
        .skill-item { background: #f0f0f0; padding: 6px 12px; border-radius: 3px; font-size: 0.85em; color: #666; }
        .summary { font-size: 1em; line-height: 1.7; color: #555; }
        .education-item { display: flex; justify-content: space-between; align-items: center; padding: 15px 0; }
        .education-left h3 { font-size: 1em; color: #000; margin-bottom: 5px; }
        .education-right { text-align: right; color: #666; font-size: 0.9em; }
        @media print { body { background: white; } .container { box-shadow: none; padding: 40px; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{first_name} {last_name}</h1>
            <div class="title">{current_title}</div>
            <div class="contact-info">
                <span>{email}</span>
                <span>{phone}</span>
                <span>{city}, {state}</span>
                <span>{linkedin_url}</span>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Summary</h2>
            <p class="summary">{summary}</p>
        </div>

        <div class="section">
            <h2 class="section-title">Experience</h2>
            <div class="job">
                <div class="job-title">{current_title}</div>
                <div class="job-company">{current_company}</div>
                <div class="job-duration">{years_experience} years</div>
                <ul style="padding-left: 20px; color: #555;">
                    {experience_bullets}
                </ul>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Skills</h2>
            <div class="skills-list">
                {skills_html}
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Education</h2>
            <div class="education-item">
                <div class="education-left">
                    <h3>{highest_degree} in {field_of_study}</h3>
                    <p>{university}</p>
                </div>
                <div class="education-right">
                    <p>{graduation_year}</p>
                    <p>GPA: {gpa}</p>
                </div>
            </div>
        </div>

        <div class="section">
            <h2 class="section-title">Details</h2>
            <p><strong>Work Authorization:</strong> {work_authorization}</p>
            <p><strong>Relocation:</strong> {willing_to_relocate}</p>
            <p><strong>Work Mode:</strong> {remote_preference}</p>
            <p><strong>Salary:</strong> {desired_salary}</p>
            <p><strong>Start Date:</strong> {start_date}</p>
        </div>
    </div>
</body>
</html>
"""
    
    def generate_summary(self, job_title: str = None) -> str:
        """Generate a professional summary based on personal details and job title."""
        experience = self.personal_details.get('years_experience', '0')
        field = self.personal_details.get('field_of_study', 'Computer Science')
        current_role = self.personal_details.get('current_title', 'Developer')
        
        if job_title:
            target_role = job_title
        else:
            target_role = current_role
        
        summary_templates = [
            f"Results-driven {target_role} with {experience} years of experience in {field}. Passionate about developing innovative solutions and leveraging cutting-edge technologies to solve complex problems. Proven track record of delivering high-quality software and collaborating effectively with cross-functional teams.",
            
            f"Experienced {target_role} with {experience} years of expertise in {field}. Skilled in developing scalable applications and implementing best practices. Strong problem-solving abilities and commitment to writing clean, maintainable code. Excellent communication skills and ability to work in fast-paced environments.",
            
            f"Dynamic {target_role} with {experience} years of experience specializing in {field}. Demonstrated ability to design and implement efficient solutions while maintaining high code quality standards. Collaborative team player with strong analytical skills and passion for continuous learning and professional development."
        ]
        
        return random.choice(summary_templates)
    
    def generate_experience_bullets(self, job_title: str = None) -> str:
        """Generate experience bullet points based on personal details."""
        if job_title:
            role = job_title.lower()
        else:
            role = self.personal_details.get('current_title', 'developer').lower()
        
        # Generate role-specific bullet points
        bullet_templates = {
            'developer': [
                f"Developed and maintained scalable applications using modern technologies and best practices",
                f"Collaborated with cross-functional teams to deliver high-quality software solutions",
                f"Implemented efficient algorithms and data structures to optimize application performance",
                f"Conducted code reviews and provided constructive feedback to improve code quality",
                f"Participated in agile development processes and contributed to sprint planning and retrospectives"
            ],
            'engineer': [
                f"Engineered robust and scalable solutions following software engineering principles",
                f"Designed system architectures and implemented technical specifications",
                f"Optimized application performance and resolved complex technical challenges",
                f"Led technical discussions and mentored junior team members",
                f"Collaborated with stakeholders to gather requirements and deliver solutions"
            ],
            'analyst': [
                f"Analyzed complex data sets to identify trends and provide actionable insights",
                f"Developed analytical models and reports to support business decision-making",
                f"Collaborated with stakeholders to understand business requirements and objectives",
                f"Presented findings and recommendations to senior management and stakeholders",
                f"Implemented data quality controls and validation processes"
            ]
        }
        
        # Default to developer bullets if role not found
        bullets = bullet_templates.get(role, bullet_templates['developer'])
        
        # Convert to HTML list
        return '\n'.join([f'<li>{bullet}</li>' for bullet in bullets])
    
    def generate_resume(self, template: str = 'modern', job_title: str = None, output_file: str = None) -> str:
        """Generate a personalized resume using the specified template."""
        if template not in self.resume_templates:
            template = 'modern'
        
        # Generate content
        summary = self.generate_summary(job_title)
        experience_bullets = self.generate_experience_bullets(job_title)
        
        # Convert skills list to HTML
        skills = self.personal_details.get('skills', [])
        if isinstance(skills, str):
            skills = [skill.strip() for skill in skills.split(',')]
        
        skills_html = '\n'.join([f'<div class="skill-item">{skill}</div>' for skill in skills])
        
        # Get template and fill in variables
        resume_template = self.resume_templates[template]
        resume_html = resume_template.format(
            **self.personal_details,
            summary=summary,
            experience_bullets=experience_bullets,
            skills_html=skills_html
        )
        
        # Save to file if specified
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(resume_html)
            print(f"Resume saved to: {output_file}")
        
        return resume_html
    
    def generate_all_templates(self, job_title: str = None, output_dir: str = "resumes") -> Dict[str, str]:
        """Generate resumes using all available templates."""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        generated_resumes = {}
        
        for template_name in self.resume_templates.keys():
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{output_dir}/{self.personal_details['first_name']}_{self.personal_details['last_name']}_{template_name}_resume_{timestamp}.html"
            
            resume_html = self.generate_resume(template_name, job_title, filename)
            generated_resumes[template_name] = filename
        
        return generated_resumes


def main():
    """Main function to run the resume generator."""
    print("🎯 Personalized Resume Generator")
    print("=" * 50)
    
    # Initialize generator
    generator = PersonalizedResumeGenerator()
    
    # Get job title for customization
    job_title = input("Enter target job title (or press Enter for current role): ").strip()
    if not job_title:
        job_title = generator.personal_details.get('current_title', 'Developer')
    
    # Choose template
    print("\nAvailable templates:")
    print("1. Modern (Recommended)")
    print("2. Professional")
    print("3. Creative")
    print("4. Minimal")
    print("5. All templates")
    
    choice = input("\nChoose template (1-5): ").strip()
    
    if choice == '5':
        # Generate all templates
        print("\n⏳ Generating all resume templates...")
        generated_files = generator.generate_all_templates(job_title)
        
        print(f"\n✅ Generated {len(generated_files)} resume templates:")
        for template, filename in generated_files.items():
            print(f"   {template.title()}: {filename}")
    
    else:
        # Generate single template
        template_map = {'1': 'modern', '2': 'professional', '3': 'creative', '4': 'minimal'}
        template = template_map.get(choice, 'modern')
        
        print(f"\n⏳ Generating {template} resume...")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"resume_{template}_{timestamp}.html"
        
        generator.generate_resume(template, job_title, filename)
        print(f"\n✅ Resume generated successfully!")
        print(f"📄 File: {filename}")
        print(f"🌐 Open in your browser to view")


if __name__ == "__main__":
    main()
