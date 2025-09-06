#!/usr/bin/env python3
"""
Simple GUI for Job Application Automation

A user-friendly interface for the job automation system.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import json
import os
from datetime import datetime

class SimpleJobAutomationGUI:
    """Simple GUI for job automation."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 Job Automation Bot")
        self.root.geometry("800x600")
        
        # Data storage
        self.scraped_jobs = {}
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create the GUI widgets."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="🚀 Job Application Automation Bot", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Search configuration
        config_frame = ttk.LabelFrame(main_frame, text="Search Configuration", padding="10")
        config_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Keywords
        ttk.Label(config_frame, text="Job Keywords:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.keywords_var = tk.StringVar(value="python developer")
        keywords_entry = ttk.Entry(config_frame, textvariable=self.keywords_var, width=40)
        keywords_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # Location
        ttk.Label(config_frame, text="Location:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.location_var = tk.StringVar(value="United States")
        location_entry = ttk.Entry(config_frame, textvariable=self.location_var, width=40)
        location_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # Platform selection
        ttk.Label(config_frame, text="Platforms:").grid(row=2, column=0, sticky=tk.W, pady=5)
        platform_frame = ttk.Frame(config_frame)
        platform_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        self.platform_vars = {}
        platforms = ['linkedin', 'indeed', 'glassdoor']
        for i, platform in enumerate(platforms):
            var = tk.BooleanVar(value=True)
            self.platform_vars[platform] = var
            cb = ttk.Checkbutton(platform_frame, text=platform.title(), variable=var)
            cb.grid(row=0, column=i, padx=(0, 10))
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        self.scrape_button = ttk.Button(button_frame, text="🔍 Scrape Jobs", command=self.start_scraping)
        self.scrape_button.grid(row=0, column=0, padx=(0, 10))
        
        self.customize_button = ttk.Button(button_frame, text="📝 Customize Resumes", command=self.customize_resumes)
        self.customize_button.grid(row=0, column=1, padx=(0, 10))
        
        self.apply_button = ttk.Button(button_frame, text="📤 Apply to Jobs", command=self.apply_to_jobs)
        self.apply_button.grid(row=0, column=2, padx=(0, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(button_frame, mode='indeterminate')
        self.progress.grid(row=0, column=3, padx=(10, 0))
        
        # Results display
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        results_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        
        # Results treeview
        columns = ('Platform', 'Company', 'Title', 'Location')
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid treeview and scrollbar
        self.results_tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        
        # Configure results frame grid weights
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(1, weight=1)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready to start!")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Log area
        log_frame = ttk.LabelFrame(main_frame, text="Activity Log", padding="10")
        log_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure log frame grid weights
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        # Initial log message
        self.log_message("GUI initialized and ready")
    
    def log_message(self, message):
        """Add message to log."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
    
    def start_scraping(self):
        """Start job scraping."""
        keywords = self.keywords_var.get()
        location = self.location_var.get()
        selected_platforms = [p for p, var in self.platform_vars.items() if var.get()]
        
        if not keywords or not location or not selected_platforms:
            messagebox.showwarning("Warning", "Please fill in all required fields")
            return
        
        # Update UI
        self.scrape_button.config(state=tk.DISABLED)
        self.progress.start()
        self.status_var.set("Scraping jobs...")
        self.log_message(f"Starting job scraping for '{keywords}' in '{location}'")
        
        # Clear previous results
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        # Start scraping in background thread
        thread = threading.Thread(target=self._scrape_jobs, args=(keywords, location, selected_platforms))
        thread.daemon = True
        thread.start()
    
    def _scrape_jobs(self, keywords, location, platforms):
        """Scrape jobs in background thread."""
        try:
            # Simulate scraping (replace with actual scraper call)
            self.log_message("Simulating job scraping...")
            
            # Mock results for demonstration
            mock_jobs = {
                'linkedin': [
                    {'company': 'TechCorp', 'title': 'Python Developer', 'location': 'San Francisco'},
                    {'company': 'Innovation Labs', 'title': 'Software Engineer', 'location': 'New York'}
                ],
                'indeed': [
                    {'company': 'StartupXYZ', 'title': 'Full Stack Developer', 'location': 'Austin'},
                    {'company': 'BigTech Inc', 'title': 'Backend Engineer', 'location': 'Seattle'}
                ],
                'glassdoor': [
                    {'company': 'RemoteCorp', 'title': 'Python Developer', 'location': 'Remote'},
                    {'company': 'LocalTech', 'title': 'Software Developer', 'location': 'Boston'}
                ]
            }
            
            # Update UI with results
            total_jobs = 0
            for platform in platforms:
                if platform in mock_jobs:
                    for job in mock_jobs[platform]:
                        values = (platform.title(), job['company'], job['title'], job['location'])
                        self.root.after(0, lambda v=values: self.results_tree.insert('', 'end', values=v))
                        total_jobs += 1
            
            # Update status
            self.root.after(0, lambda: self._scraping_completed(total_jobs))
            
        except Exception as e:
            self.root.after(0, lambda: self._scraping_error(str(e)))
    
    def _scraping_completed(self, total_jobs):
        """Handle scraping completion."""
        self.progress.stop()
        self.scrape_button.config(state=tk.NORMAL)
        self.status_var.set(f"Scraping completed! Found {total_jobs} jobs")
        self.log_message(f"Job scraping completed: {total_jobs} jobs found")
        
        # Store results for later use
        self.scraped_jobs = {'total': total_jobs}
    
    def _scraping_error(self, error):
        """Handle scraping error."""
        self.progress.stop()
        self.scrape_button.config(state=tk.NORMAL)
        self.status_var.set(f"Scraping failed: {error}")
        self.log_message(f"Scraping error: {error}")
        messagebox.showerror("Error", f"Scraping failed:\n{error}")
    
    def customize_resumes(self):
        """Start resume customization."""
        if not self.scraped_jobs:
            messagebox.showwarning("Warning", "Please scrape jobs first")
            return
        
        self.log_message("Starting resume customization...")
        self.status_var.set("Customizing resumes...")
        
        # Simulate resume customization
        thread = threading.Thread(target=self._customize_resumes)
        thread.daemon = True
        thread.start()
    
    def _customize_resumes(self):
        """Customize resumes in background."""
        try:
            # Simulate work
            import time
            time.sleep(2)
            
            self.root.after(0, lambda: self.log_message("Resume customization completed"))
            self.root.after(0, lambda: self.status_var.set("Resumes customized successfully!"))
            
        except Exception as e:
            self.root.after(0, lambda: self.log_message(f"Resume customization error: {e}"))
    
    def apply_to_jobs(self):
        """Start job applications."""
        if not self.scraped_jobs:
            messagebox.showwarning("Warning", "Please scrape jobs first")
            return
        
        self.log_message("Starting job applications...")
        self.status_var.set("Applying to jobs...")
        
        # Simulate job applications
        thread = threading.Thread(target=self._apply_to_jobs)
        thread.daemon = True
        thread.start()
    
    def _apply_to_jobs(self):
        """Apply to jobs in background."""
        try:
            # Simulate work
            import time
            time.sleep(3)
            
            self.root.after(0, lambda: self.log_message("Job applications completed"))
            self.root.after(0, lambda: self.status_var.set("Applications submitted successfully!"))
            
        except Exception as e:
            self.root.after(0, lambda: self.log_message(f"Job application error: {e}"))


def main():
    """Main function to run the GUI."""
    root = tk.Tk()
    app = SimpleJobAutomationGUI(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main() 