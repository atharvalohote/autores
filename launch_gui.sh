#!/bin/bash

echo "🚀 Launching Job Automation GUI..."
echo "========================================"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install required packages if not already installed
echo "Checking dependencies..."
pip install flask requests beautifulsoup4 selenium webdriver-manager lxml

# Launch the updated GUI
echo "Starting the updated web GUI on port 5001..."
echo "The GUI will open at: http://127.0.0.1:5001"
python3 updated_web_gui.py 