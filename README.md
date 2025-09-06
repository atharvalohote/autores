# 🚀 Complete Job Application System

A comprehensive, fully-automated job hunting system that scrapes jobs from Indian job platforms, generates personalized resumes, and helps you apply to relevant positions.

## ✨ Features

### 🔍 **Advanced Job Scraping**
- **20+ Job Platforms**: Naukri, Indeed India, Monster, TimesJobs, Shine, LinkedIn India, and more
- **Smart Filtering**: Recent jobs, remote positions, experience-based filtering
- **Anti-Detection**: Advanced scraping with rate limiting and realistic user agents
- **Real-time Results**: Live job data with company details, salaries, and locations

### 📝 **Personalized Resume Generation**
- **Multiple Templates**: Modern, Professional, Creative, and Minimal designs
- **Job-Specific Customization**: Tailored content based on target job titles
- **Professional Formatting**: Clean, ATS-friendly HTML resumes
- **Auto-Generated Content**: Smart summaries and experience bullets

### 🎯 **Job Application Automation**
- **One-Click Applications**: Direct links to job postings
- **Application Tracking**: Monitor your job search progress
- **Market Analysis**: Insights into job trends and opportunities
- **Smart Recommendations**: Platform and location suggestions

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- Chrome browser (for Selenium automation)
- Git

### Quick Setup

1. **Clone the repository**
```bash
git clone https://github.com/atharvalohote/auto-resume-sender.git
cd auto-resume-sender
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure your details**
Edit `personal_details.json` with your information:
```json
{
  "first_name": "Your Name",
  "last_name": "Your Last Name",
  "email": "your.email@example.com",
  "phone": "Your Phone",
  "city": "Your City",
  "current_title": "Your Current Role",
  "skills": ["Python", "JavaScript", "React"],
  "years_experience": "2"
}
```

4. **Run the system**
```bash
# Simple launcher
python run_system.py

# Or use the shell script
./run_job_system.sh
```

## 🚀 Usage

### Quick Start
```bash
python run_system.py
```

### Advanced Usage

#### 1. **Job Scraping**
```python
from indian_job_scraper import IndianJobScraper

scraper = IndianJobScraper()
jobs = scraper.scrape_all_platforms("python developer", "Pune")
```

#### 2. **Resume Generation**
```python
from personalized_resume_generator import PersonalizedResumeGenerator

generator = PersonalizedResumeGenerator()
generator.generate_resume("modern", "Software Engineer", "resume.html")
```

#### 3. **Complete Workflow**
```python
from complete_job_system import CompleteJobSystem

system = CompleteJobSystem()
system.run_complete_workflow()
```

## 📊 Supported Job Platforms

| Platform | Status | Features |
|----------|--------|----------|
| **Naukri.com** | ✅ Active | Full scraping, salary data |
| **Indeed India** | ✅ Active | Remote jobs, recent postings |
| **Monster India** | ✅ Active | Experience filtering |
| **TimesJobs** | ✅ Active | Company insights |
| **Shine.com** | ✅ Active | Location-based search |
| **LinkedIn India** | ✅ Active | Professional network |
| **AngelList** | ✅ Active | Startup jobs |
| **Hirect** | ✅ Active | Direct hiring |

## 🎨 Resume Templates

### Modern Template
- Clean, professional design
- Gradient headers
- Responsive layout
- Perfect for tech roles

### Professional Template
- Traditional business format
- Times New Roman font
- Conservative styling
- Ideal for corporate positions

### Creative Template
- Eye-catching design
- Colorful elements
- Modern typography
- Great for design/creative roles

### Minimal Template
- Simple, clean layout
- Focus on content
- ATS-friendly
- Universal appeal

## 📈 Job Market Analysis

The system provides comprehensive analytics:

- **Job Distribution**: By platform, location, company
- **Salary Insights**: Range analysis and trends
- **Skill Demand**: Most requested technologies
- **Market Trends**: Growth areas and opportunities
- **Application Strategy**: Optimal timing and approach

## 🔧 Configuration

### Personal Details (`personal_details.json`)
```json
{
  "first_name": "Atharva",
  "last_name": "Lohote",
  "email": "atharvalohote@gmail.com",
  "phone": "7843031374",
  "city": "Pune",
  "state": "Maharashtra",
  "current_title": "Python AI Developer",
  "years_experience": "2",
  "skills": ["Python", "AI", "React Native", "C/C++"],
  "highest_degree": "Btech",
  "field_of_study": "Computer Science Engineering",
  "university": "Vishvakarma University Pune",
  "graduation_year": "2026"
}
```

### System Configuration
- **Rate Limiting**: Configurable delays between requests
- **Platform Selection**: Enable/disable specific job sites
- **Output Formats**: JSON, HTML, PDF options
- **Browser Settings**: Headless mode, user agents

## 🛡️ Anti-Detection Features

- **Realistic User Agents**: Rotating browser signatures
- **Rate Limiting**: Intelligent delays between requests
- **Proxy Support**: IP rotation capabilities
- **Session Management**: Persistent cookies and headers
- **Error Handling**: Graceful failure recovery

## 📁 Project Structure

```
auto-resume-sender/
├── 📄 indian_job_scraper.py          # Main job scraping engine
├── 📄 personalized_resume_generator.py # Resume creation system
├── 📄 complete_job_system.py         # Integrated workflow
├── 📄 run_system.py                  # Simple launcher
├── 📄 personal_details.json          # Your information
├── 📄 requirements.txt               # Dependencies
├── 📄 run_job_system.sh             # Shell launcher
├── 📁 resumes/                       # Generated resumes
├── 📁 scraped_jobs/                  # Job data
└── 📄 README.md                      # This file
```

## 🚨 Important Notes

### Legal Compliance
- ✅ Respects robots.txt files
- ✅ Implements rate limiting
- ✅ Uses public job listings only
- ✅ No personal data collection

### Best Practices
- 🔄 Run during business hours
- ⏱️ Use reasonable delays between requests
- 🎯 Focus on relevant job matches
- 📝 Customize resumes for each application

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/atharvalohote/auto-resume-sender/issues)
- **Email**: atharvalohote@gmail.com
- **LinkedIn**: [atharvalohote](https://www.linkedin.com/in/atharvalohote)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Beautiful Soup for web scraping
- Selenium for browser automation
- All the job platforms for providing opportunities
- The open-source community for inspiration

---

**Made with ❤️ by Atharva Lohote**

*Good luck with your job search! 🍀*