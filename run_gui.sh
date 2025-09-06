#!/bin/bash

# Job Automation Bot GUI Launcher
echo "🚀 Starting Job Automation Bot Web GUI..."
echo "=" * 50

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment and install dependencies
echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install flask

# Start the web GUI
echo "Starting web interface..."
echo "The GUI will open automatically in your browser."
echo "If it doesn't open, go to: http://127.0.0.1:5000"
echo "=" * 50

python3 web_gui.py 