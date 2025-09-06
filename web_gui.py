#!/usr/bin/env python3
"""
Web-based GUI for Job Application Automation

A simple web interface that works on all systems including macOS.
"""

from flask import Flask, render_template_string, request, jsonify
import threading
import webbrowser
import time

app = Flask(__name__)

# Global state
current_status = "Ready to start!"
scraped_jobs = {}

# Simple HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>🚀 Job Automation Bot</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f0f0f0; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; text-align: center; margin-bottom: 30px; }
        .form-group { margin-bottom: 20px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #34495e; }
        input[type="text"], select { width: 100%; padding: 10px; border: 2px solid #ddd; border-radius: 5px; font-size: 16px; }
        .checkbox-group { display: flex; gap: 20px; flex-wrap: wrap; }
        .checkbox-item { display: flex; align-items: center; gap: 5px; }
        .btn { background: #3498db; color: white; border: none; padding: 15px 30px; border-radius: 5px; font-size: 16px; cursor: pointer; margin-right: 10px; margin-bottom: 10px; }
        .btn:hover { background: #2980b9; }
        .btn:disabled { background: #bdc3c7; cursor: not-allowed; }
        .btn-success { background: #27ae60; }
        .btn-warning { background: #f39c12; }
        .status { background: #ecf0f1; border: 2px solid #bdc3c7; border-radius: 5px; padding: 15px; margin: 20px 0; font-weight: bold; }
        .progress { width: 100%; height: 20px; background: #ecf0f1; border-radius: 10px; overflow: hidden; margin: 20px 0; }
        .progress-bar { height: 100%; background: linear-gradient(90deg, #3498db, #9b59b6); width: 0%; transition: width 0.3s ease; }
        .results { margin-top: 30px; }
        .results table { width: 100%; border-collapse: collapse; }
        .results th, .results td { padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }
        .results th { background: #ecf0f1; font-weight: bold; }
        .log { background: #2c3e50; color: white; padding: 20px; border-radius: 5px; font-family: monospace; max-height: 200px; overflow-y: auto; }
        .log-entry { margin-bottom: 5px; }
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 20px; margin: 20px 0; }
        .stat-card { background: #3498db; color: white; padding: 20px; border-radius: 10px; text-align: center; }
        .stat-number { font-size: 2em; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Job Application Automation Bot</h1>
        
        <!-- Search Configuration -->
        <div class="form-group">
            <label>Job Keywords:</label>
            <input type="text" id="keywords" value="python developer" placeholder="Enter job keywords">
        </div>
        
        <div class="form-group">
            <label>Location:</label>
            <input type="text" id="location" value="United States" placeholder="Enter location">
        </div>
        
        <div class="form-group">
            <label>Platforms:</label>
            <div class="checkbox-group">
                <div class="checkbox-item">
                    <input type="checkbox" id="linkedin" checked>
                    <label for="linkedin">LinkedIn</label>
                </div>
                <div class="checkbox-item">
                    <input type="checkbox" id="indeed" checked>
                    <label for="indeed">Indeed</label>
                </div>
                <div class="checkbox-item">
                    <input type="checkbox" id="glassdoor" checked>
                    <label for="glassdoor">Glassdoor</label>
                </div>
            </div>
        </div>
        
        <!-- Control Buttons -->
        <button class="btn" onclick="startScraping()">🔍 Start Scraping</button>
        <button class="btn btn-success" onclick="customizeResumes()" id="customizeBtn" disabled>📝 Customize Resumes</button>
        <button class="btn btn-warning" onclick="applyToJobs()" id="applyBtn" disabled>📤 Apply to Jobs</button>
        
        <div class="progress hidden" id="progressBar">
            <div class="progress-bar"></div>
        </div>
        
        <!-- Status -->
        <div class="status" id="status">Ready to start!</div>
        
        <!-- Statistics -->
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number" id="totalJobs">0</div>
                <div>Jobs Found</div>
            </div>
            <div class="stat-card">
                <div class="stat-number" id="totalResumes">0</div>
                <div>Resumes Created</div>
            </div>
            <div class="stat-card">
                <div class="stat-number" id="totalApplications">0</div>
                <div>Applications</div>
            </div>
        </div>
        
        <!-- Results -->
        <div class="results">
            <h3>📋 Job Results</h3>
            <table id="resultsTable">
                <thead>
                    <tr>
                        <th>Platform</th>
                        <th>Company</th>
                        <th>Title</th>
                        <th>Location</th>
                    </tr>
                </thead>
                <tbody id="resultsBody">
                    <tr>
                        <td colspan="4" style="text-align: center; color: #999;">No jobs found yet</td>
                    </tr>
                </tbody>
            </table>
        </div>
        
        <!-- Activity Log -->
        <div class="log" id="activityLog">
            <div class="log-entry">[{{ current_time }}] System initialized and ready</div>
        </div>
    </div>
    
    <script>
        let isRunning = false;
        
        function log(message) {
            const log = document.getElementById('activityLog');
            const timestamp = new Date().toLocaleTimeString();
            const entry = document.createElement('div');
            entry.className = 'log-entry';
            entry.textContent = `[${timestamp}] ${message}`;
            log.appendChild(entry);
            log.scrollTop = log.scrollHeight;
        }
        
        function updateStatus(message) {
            document.getElementById('status').textContent = message;
        }
        
        function updateStats(jobs, resumes, applications) {
            document.getElementById('totalJobs').textContent = jobs;
            document.getElementById('totalResumes').textContent = resumes;
            document.getElementById('totalApplications').textContent = applications;
        }
        
        function showProgress() {
            document.getElementById('progressBar').classList.remove('hidden');
            isRunning = true;
        }
        
        function hideProgress() {
            document.getElementById('progressBar').classList.add('hidden');
            isRunning = false;
        }
        
        function startScraping() {
            if (isRunning) return;
            
            const keywords = document.getElementById('keywords').value;
            const location = document.getElementById('location').value;
            const platforms = [];
            
            if (document.getElementById('linkedin').checked) platforms.push('linkedin');
            if (document.getElementById('indeed').checked) platforms.push('indeed');
            if (document.getElementById('glassdoor').checked) platforms.push('glassdoor');
            
            if (!keywords || !location || platforms.length === 0) {
                alert('Please fill in all required fields');
                return;
            }
            
            showProgress();
            updateStatus('Scraping jobs...');
            log(`Starting job scraping for '${keywords}' in '${location}'`);
            
            // Clear previous results
            document.getElementById('resultsBody').innerHTML = '<tr><td colspan="4" style="text-align: center; color: #999;">Searching for jobs...</td></tr>';
            
            // Simulate scraping
            setTimeout(() => {
                simulateScrapingResults(platforms);
            }, 2000);
        }
        
        function simulateScrapingResults(platforms) {
            const mockJobs = {
                'linkedin': [
                    {company: 'TechCorp', title: 'Python Developer', location: 'San Francisco'},
                    {company: 'Innovation Labs', title: 'Software Engineer', location: 'New York'}
                ],
                'indeed': [
                    {company: 'StartupXYZ', title: 'Full Stack Developer', location: 'Austin'},
                    {company: 'BigTech Inc', title: 'Backend Engineer', location: 'Seattle'}
                ],
                'glassdoor': [
                    {company: 'RemoteCorp', title: 'Python Developer', location: 'Remote'},
                    {company: 'LocalTech', title: 'Software Developer', location: 'Boston'}
                ]
            };
            
            const tbody = document.getElementById('resultsBody');
            tbody.innerHTML = '';
            
            let totalJobs = 0;
            platforms.forEach(platform => {
                if (mockJobs[platform]) {
                    mockJobs[platform].forEach(job => {
                        const row = tbody.insertRow();
                        row.innerHTML = `
                            <td>${platform.charAt(0).toUpperCase() + platform.slice(1)}</td>
                            <td>${job.company}</td>
                            <td>${job.title}</td>
                            <td>${job.location}</td>
                        `;
                        totalJobs++;
                    });
                }
            });
            
            updateStats(totalJobs, 0, 0);
            updateStatus(`Scraping completed! Found ${totalJobs} jobs`);
            log(`Job scraping completed: ${totalJobs} jobs found`);
            hideProgress();
            
            // Enable next step
            document.getElementById('customizeBtn').disabled = false;
        }
        
        function customizeResumes() {
            if (isRunning) return;
            
            showProgress();
            updateStatus('Customizing resumes...');
            log('Starting resume customization...');
            
            setTimeout(() => {
                updateStatus('Resumes customized successfully!');
                log('Resume customization completed');
                hideProgress();
                
                document.getElementById('applyBtn').disabled = false;
                updateStats(document.getElementById('totalJobs').textContent, 6, 0);
            }, 3000);
        }
        
        function applyToJobs() {
            if (isRunning) return;
            
            showProgress();
            updateStatus('Submitting job applications...');
            log('Starting job applications...');
            
            setTimeout(() => {
                updateStatus('Applications submitted successfully!');
                log('Job applications completed');
                hideProgress();
                
                updateStats(document.getElementById('totalJobs').textContent, 6, 6);
            }, 4000);
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Main page."""
    return render_template_string(HTML_TEMPLATE, current_time=time.strftime("%H:%M:%S"))

def open_browser():
    """Open the web browser automatically."""
    time.sleep(1.5)
    webbrowser.open('http://127.0.0.1:5000')

def main():
    """Main function to run the web GUI."""
    print("🚀 Starting Job Automation Web GUI...")
    print("=" * 50)
    print("The web interface will open automatically in your browser.")
    print("If it doesn't open, go to: http://127.0.0.1:5000")
    print("=" * 50)
    
    # Open browser in background thread
    thread = threading.Thread(target=open_browser)
    thread.daemon = True
    thread.start()
    
    # Start Flask app
    app.run(debug=False, host='127.0.0.1', port=5000)

if __name__ == "__main__":
    main() 