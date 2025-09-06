#!/bin/bash

echo "🚀 Complete Job Application Automation System"
echo "=============================================="
echo "This system will automatically:"
echo "1. Scrape jobs from 10+ platforms"
echo "2. Store all your personal details"
echo "3. Auto-fill every application form"
echo "4. Upload resumes automatically"
echo "5. Submit applications without manual work"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install required packages
echo "Installing required packages..."
pip install requests beautifulsoup4 selenium webdriver-manager lxml

# Check if all required modules are available
echo "Checking system requirements..."
python3 -c "
import sys
required_modules = ['personal_details_manager', 'super_scraper', 'resume_editor', 'job_applicator']
missing_modules = []

for module in required_modules:
    try:
        __import__(module)
        print(f'✅ {module}')
    except ImportError:
        missing_modules.append(module)
        print(f'❌ {module}')

if missing_modules:
    print(f'\n❌ Missing modules: {', '.join(missing_modules)}')
    print('Please ensure all required modules are available.')
    sys.exit(1)
else:
    print('\n✅ All required modules are available!')
"

# If all modules are available, run the system
if [ $? -eq 0 ]; then
    echo ""
    echo "🎯 Starting Complete Automation System..."
    echo "The system will guide you through the setup process."
    echo ""
    python3 complete_automation_system.py
else
    echo ""
    echo "❌ System requirements not met. Please check the missing modules above."
    echo "You may need to create the missing Python files first."
fi

# Deactivate virtual environment
deactivate

echo ""
echo "🏁 Automation system finished." 