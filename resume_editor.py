#!/usr/bin/env python3
"""
Resume Editor for Job Application Automation

This module automatically customizes resumes based on job descriptions,
ensuring optimal keyword matching and relevance for each application.
"""

import re
import json
import os
from typing import Dict, List, Optional
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ResumeEditor:
    """Automatically customizes resumes based on job descriptions."""
    
    def __init__(self, resume_template_path: str = None):
        """Initialize the Resume Editor."""
        self.resume_template_path = resume_template_path
        self.resume_template = self._get_default_template()
        
        if resume_template_path and os.path.exists(resume_template_path):
            self.resume_template = self._load_resume_template(resume_template_path)
    
    def _get_default_template(self) -> Dict:
        """Get default resume template structure."""
        return {
            'personal_info': {
                'name': 'Your Name',
                'email': 'your.email@example.com',
                'phone': '(555) 123-4567',
                'location': 'City, State',
                'linkedin': 'linkedin.com/in/yourprofile',
                'github': 'github.com/yourusername'
            },
            'professional_summary': {
                'content': 'Experienced software developer with expertise in Python, web development, and data analysis.',
                'keywords': ['python', 'web development', 'data analysis']
            },
            'work_experience': [
                {
                    'title': 'Software Developer',
                    'company': 'Tech Company',
                    'duration': '2022 - Present',
                    'description': 'Developed web applications using Python and modern frameworks.',
                    'achievements': ['Improved application performance by 25%'],
                    'technologies': ['Python', 'Django', 'React', 'PostgreSQL']
                }
            ],
            'technical_skills': {
                'programming_languages': ['Python', 'JavaScript', 'SQL'],
                'frameworks': ['Django', 'React', 'Flask'],
                'tools': ['Git', 'Docker', 'AWS'],
                'databases': ['PostgreSQL', 'MongoDB']
            },
            'education': {
                'degree': 'Bachelor of Science in Computer Science',
                'university': 'University Name',
                'graduation_year': '2022',
                'gpa': '3.8/4.0'
            }
        }
    
    def analyze_job_description(self, job_description: str) -> Dict:
        """Analyze job description to extract key requirements."""
        analysis = {
            'required_skills': [],
            'technologies': [],
            'experience_level': 'mid',
            'keywords': []
        }
        
        # Extract skills and technologies
        skill_patterns = [
            r'required.*?skills?[:\s]+([^.]+)',
            r'qualifications?[:\s]+([^.]+)',
            r'experience.*?with[:\s]+([^.]+)'
        ]
        
        for pattern in skill_patterns:
            matches = re.findall(pattern, job_description, re.IGNORECASE)
            for match in matches:
                skills = [s.strip() for s in match.split(',')]
                analysis['required_skills'].extend(skills)
        
        # Extract technologies
        tech_keywords = ['python', 'javascript', 'java', 'react', 'django', 'flask', 'sql', 'aws', 'docker']
        for tech in tech_keywords:
            if tech.lower() in job_description.lower():
                analysis['technologies'].append(tech)
        
        # Extract experience level
        if any(word in job_description.lower() for word in ['senior', 'lead', 'principal']):
            analysis['experience_level'] = 'senior'
        elif any(word in job_description.lower() for word in ['entry', 'junior']):
            analysis['experience_level'] = 'entry'
        
        return analysis
    
    def customize_resume(self, job_info: Dict, job_description: str) -> Dict:
        """Customize resume based on job information and description."""
        logger.info(f"Customizing resume for {job_info.get('title', 'Unknown Position')}")
        
        # Analyze job description
        job_analysis = self.analyze_job_description(job_description)
        
        # Create customized resume
        customized_resume = self.resume_template.copy()
        
        # Customize professional summary
        customized_resume['professional_summary'] = self._customize_summary(job_analysis, job_info)
        
        # Customize skills section
        customized_resume['technical_skills'] = self._customize_skills(job_analysis, job_info)
        
        # Add customization metadata
        customized_resume['customization_info'] = {
            'job_title': job_info.get('title', ''),
            'company': job_info.get('company', ''),
            'customized_at': datetime.now().isoformat(),
            'job_analysis': job_analysis
        }
        
        return customized_resume
    
    def _customize_summary(self, job_analysis: Dict, job_info: Dict) -> Dict:
        """Customize professional summary based on job requirements."""
        summary = self.resume_template['professional_summary'].copy()
        
        required_skills = job_analysis.get('required_skills', [])
        technologies = job_analysis.get('technologies', [])
        
        if required_skills:
            skills_text = ', '.join(required_skills[:5])
            summary['content'] = f"Experienced software developer with expertise in {skills_text}. "
        else:
            summary['content'] = "Experienced software developer with strong technical skills. "
        
        if technologies:
            tech_text = ', '.join(technologies[:3])
            summary['content'] += f"Proficient in {tech_text} and related technologies. "
        
        summary['content'] += "Passionate about creating efficient solutions and learning new technologies."
        summary['keywords'] = list(set(summary['keywords'] + required_skills + technologies))
        
        return summary
    
    def _customize_skills(self, job_analysis: Dict, job_info: Dict) -> Dict:
        """Customize technical skills based on job requirements."""
        skills = self.resume_template['technical_skills'].copy()
        
        required_skills = job_analysis.get('required_skills', [])
        technologies = job_analysis.get('technologies', [])
        
        # Reorder skills to prioritize job requirements
        for skill in reversed(required_skills):
            if skill.lower() in [s.lower() for s in skills['programming_languages']]:
                skills['programming_languages'].remove(skill)
                skills['programming_languages'].insert(0, skill)
            elif skill.lower() in [s.lower() for s in skills['frameworks']]:
                skills['frameworks'].remove(skill)
                skills['frameworks'].insert(0, skill)
        
        return skills
    
    def generate_resume_text(self, customized_resume: Dict) -> str:
        """Generate plain text resume."""
        lines = []
        
        # Personal info
        personal = customized_resume['personal_info']
        lines.append(f"{personal['name']}")
        lines.append(f"{personal['email']} | {personal['phone']} | {personal['location']}")
        lines.append(f"LinkedIn: {personal['linkedin']} | GitHub: {personal['github']}")
        lines.append("")
        
        # Summary
        lines.append("PROFESSIONAL SUMMARY")
        lines.append("-" * 50)
        lines.append(customized_resume['professional_summary']['content'])
        lines.append("")
        
        # Skills
        lines.append("TECHNICAL SKILLS")
        lines.append("-" * 50)
        skills = customized_resume['technical_skills']
        lines.append(f"Programming Languages: {', '.join(skills['programming_languages'])}")
        lines.append(f"Frameworks: {', '.join(skills['frameworks'])}")
        lines.append(f"Tools: {', '.join(skills['tools'])}")
        lines.append("")
        
        # Experience
        lines.append("WORK EXPERIENCE")
        lines.append("-" * 50)
        for exp in customized_resume['work_experience']:
            lines.append(f"{exp['title']} - {exp['company']}")
            lines.append(f"{exp['duration']}")
            lines.append(exp['description'])
            lines.append("")
        
        return "\n".join(lines)
    
    def save_resume(self, customized_resume: Dict, output_path: str):
        """Save customized resume to file."""
        try:
            content = self.generate_resume_text(customized_resume)
            
            # Handle directory creation properly
            directory = os.path.dirname(output_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"Resume saved to: {output_path}")
            
        except Exception as e:
            logger.error(f"Error saving resume: {e}")
            raise


def main():
    """Example usage of the Resume Editor."""
    print("🎯 Resume Editor - Job Application Automation")
    
    editor = ResumeEditor()
    
    job_info = {
        'title': 'Senior Python Developer',
        'company': 'TechCorp Solutions',
        'location': 'San Francisco, CA'
    }
    
    job_description = """
    We are seeking a Senior Python Developer to join our growing team.
    
    Required Skills:
    - Python programming experience
    - Django or Flask framework knowledge
    - Database design and SQL
    - RESTful API development
    - Git version control
    
    Preferred Skills:
    - React or Angular frontend experience
    - AWS cloud services
    - Docker containerization
    """
    
    print(f"Customizing resume for: {job_info['title']} at {job_info['company']}")
    
    # Customize resume
    customized_resume = editor.customize_resume(job_info, job_description)
    
    # Save resume
    output_path = f"customized_resumes/{job_info['company'].replace(' ', '_')}_resume.txt"
    editor.save_resume(customized_resume, output_path)
    
    print(f"✅ Resume customized and saved to: {output_path}")


if __name__ == "__main__":
    main() 