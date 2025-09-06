#!/bin/bash

echo "🚀 Launching Complete Job Application System..."
echo "================================================"

# Check if Python is available
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ Python not found. Please install Python 3.7+"
    exit 1
fi

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "🔧 Activating virtual environment..."
    source venv/bin/activate
fi

# Check if requirements are installed
echo "📦 Checking dependencies..."
$PYTHON_CMD -c "import requests, bs4, selenium" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Some dependencies missing. Installing..."
    pip install -r requirements.txt
fi

# Check if personal details exist
if [ ! -f "personal_details.json" ]; then
    echo "❌ personal_details.json not found!"
    echo "Please create it with your details first."
    exit 1
fi

echo "✅ All checks passed!"
echo "🎯 Starting the job system..."
echo ""

# Run the system
$PYTHON_CMD run_system.py


