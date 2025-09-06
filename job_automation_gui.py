#!/usr/bin/env python3
"""
Job Application Automation GUI

A user-friendly graphical interface for the complete job automation system.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import json
import os
from datetime import datetime
import webbrowser

# Import our automation modules
try:
    from multi_platform_scraper import MultiPlatformJobScraper
    from resume_editor import ResumeEditor
    from job_applicator import JobApplicator
    MODULES_AVAILABLE = True
except ImportError as e:
    MODULES_AVAILABLE = False
    print(f"Some modules not available: {e}")

class JobAutomationGUI:
    """Main GUI application for job automation."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 Job Application Automation Bot")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize components
        self.scraper = None
        self.resume_editor = None
        self.applicator = None
        
        # Data storage
        self.scraped_jobs = {}
        self.customized_resumes = {}
        self.application_results = {}
        
        # Create GUI
        self.create_widgets()
        self.setup_styles()
        
        # Check module availability
        if not MODULES_AVAILABLE:
            messagebox.showwarning(
                "Modules Not Available",
                "Some automation modules are not available.\nPlease ensure all dependencies are installed."
            )
    
    def setup_styles(self):
        """Configure modern styling for the GUI."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), foreground='#2c3e50')
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'), foreground='#34495e')
        style.configure('Success.TLabel', foreground='#27ae60')
        style.configure('Error.TLabel', foreground='#e74c3c')
        
        # Configure buttons
        style.configure('Action.TButton', font=('Arial', 10, 'bold'), padding=10)
        style.configure('Success.TButton', background='#27ae60', foreground='white')
        style.configure('Warning.TButton', background='#f39c12', foreground='white')
    
    def create_widgets(self):
        """Create all GUI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="🚀 Job Application Automation Bot", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Configure notebook weights
        main_frame.rowconfigure(1, weight=1)
        
        # Create tabs
        self.create_job_scraping_tab(notebook)
        self.create_resume_customization_tab(notebook)
        self.create_job_application_tab(notebook)
        self.create_dashboard_tab(notebook)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready to start job automation!")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def create_job_scraping_tab(self, notebook):
        """Create the job scraping tab."""
        scraping_frame = ttk.Frame(notebook)
        notebook.add(scraping_frame, text="🔍 Job Scraping")
        
        # Search configuration
        config_frame = ttk.LabelFrame(scraping_frame, text="Search Configuration", padding="10")
        config_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10), padx=10)
        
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
        platforms = ['linkedin', 'indeed', 'glassdoor', 'ziprecruiter', 'monster']
        for i, platform in enumerate(platforms):
            var = tk.BooleanVar(value=True)
            self.platform_vars[platform] = var
            cb = ttk.Checkbutton(platform_frame, text=platform.title(), variable=var)
            cb.grid(row=0, column=i, padx=(0, 10))
        
        # Scraping controls
        control_frame = ttk.Frame(scraping_frame)
        control_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        self.scrape_button = ttk.Button(
            control_frame, 
            text="🚀 Start Scraping", 
            command=self.start_scraping,
            style='Action.TButton'
        )
        self.scrape_button.grid(row=0, column=0, padx=(0, 10))
        
        self.stop_scraping_button = ttk.Button(
            control_frame, 
            text="⏹️ Stop Scraping", 
            command=self.stop_scraping,
            state=tk.DISABLED
        )
        self.stop_scraping_button.grid(row=0, column=1, padx=(0, 10))
        
        # Progress bar
        self.scraping_progress = ttk.Progressbar(control_frame, mode='indeterminate')
        self.scraping_progress.grid(row=0, column=2, padx=(0, 10))
        
        # Results display
        results_frame = ttk.LabelFrame(scraping_frame, text="Scraped Jobs", padding="10")
        results_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0), padx=10)
        
        # Configure grid weights
        scraping_frame.columnconfigure(0, weight=1)
        scraping_frame.rowconfigure(2, weight=1)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(1, weight=1)
        
        # Results treeview
        columns = ('Platform', 'Company', 'Title', 'Location', 'URL')
        self.jobs_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.jobs_tree.heading(col, text=col)
            self.jobs_tree.column(col, width=150)
        
        # Scrollbars
        jobs_scrollbar_y = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.jobs_tree.yview)
        jobs_scrollbar_x = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL, command=self.jobs_tree.xview)
        self.jobs_tree.configure(yscrollcommand=jobs_scrollbar_y.set, xscrollcommand=jobs_scrollbar_x.set)
        
        # Grid treeview and scrollbars
        self.jobs_tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        jobs_scrollbar_y.grid(row=1, column=1, sticky=(tk.N, tk.S))
        jobs_scrollbar_x.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        # Results summary
        self.scraping_summary = ttk.Label(results_frame, text="No jobs scraped yet")
        self.scraping_summary.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
    
    def create_resume_customization_tab(self, notebook):
        """Create the resume customization tab."""
        resume_frame = ttk.Frame(notebook)
        notebook.add(resume_frame, text="📝 Resume Customization")
        
        # Resume template selection
        template_frame = ttk.LabelFrame(resume_frame, text="Resume Template", padding="10")
        template_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10), padx=10)
        
        ttk.Label(template_frame, text="Template File:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.template_path_var = tk.StringVar()
        template_entry = ttk.Entry(template_frame, textvariable=self.template_path_var, width=50)
        template_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        browse_button = ttk.Button(template_frame, text="Browse", command=self.browse_template)
        browse_button.grid(row=0, column=2, padx=(10, 0), pady=5)
        
        # Customization controls
        control_frame = ttk.Frame(resume_frame)
        control_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        self.customize_button = ttk.Button(
            control_frame, 
            text="🔧 Customize Resumes", 
            command=self.start_resume_customization,
            style='Action.TButton'
        )
        self.customize_button.grid(row=0, column=0, padx=(0, 10))
        
        # Progress bar
        self.resume_progress = ttk.Progressbar(control_frame, mode='indeterminate')
        self.resume_progress.grid(row=0, column=1, padx=(0, 10))
        
        # Results display
        results_frame = ttk.LabelFrame(resume_frame, text="Customized Resumes", padding="10")
        results_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0), padx=10)
        
        # Configure grid weights
        resume_frame.columnconfigure(0, weight=1)
        resume_frame.rowconfigure(2, weight=1)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(1, weight=1)
        
        # Results treeview
        columns = ('Job Title', 'Company', 'Resume File', 'Status')
        self.resumes_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.resumes_tree.heading(col, text=col)
            self.resumes_tree.column(col, width=150)
        
        # Scrollbars
        resumes_scrollbar_y = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.resumes_tree.yview)
        resumes_scrollbar_x = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL, command=self.resumes_tree.xview)
        self.resumes_tree.configure(yscrollcommand=resumes_scrollbar_y.set, xscrollcommand=resumes_scrollbar_x.set)
        
        # Grid treeview and scrollbars
        self.resumes_tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        resumes_scrollbar_y.grid(row=1, column=1, sticky=(tk.N, tk.S))
        resumes_scrollbar_x.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        # Results summary
        self.resume_summary = ttk.Label(results_frame, text="No resumes customized yet")
        self.resume_summary.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
    
    def create_job_application_tab(self, notebook):
        """Create the job application tab."""
        apply_frame = ttk.Frame(notebook)
        notebook.add(apply_frame, text="📤 Job Applications")
        
        # Application configuration
        config_frame = ttk.LabelFrame(apply_frame, text="Application Settings", padding="10")
        config_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10), padx=10)
        
        # Resume directory
        ttk.Label(config_frame, text="Resume Directory:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.resume_dir_var = tk.StringVar(value="customized_resumes/")
        resume_dir_entry = ttk.Entry(config_frame, textvariable=self.resume_dir_var, width=50)
        resume_dir_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        browse_resume_dir_button = ttk.Button(config_frame, text="Browse", command=self.browse_resume_dir)
        browse_resume_dir_button.grid(row=0, column=2, padx=(10, 0), pady=5)
        
        # Application controls
        control_frame = ttk.Frame(apply_frame)
        control_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        self.apply_button = ttk.Button(
            control_frame, 
            text="🚀 Start Applications", 
            command=self.start_job_applications,
            style='Action.TButton'
        )
        self.apply_button.grid(row=0, column=0, padx=(0, 10))
        
        self.stop_apply_button = ttk.Button(
            control_frame, 
            text="⏹️ Stop Applications", 
            command=self.stop_job_applications,
            state=tk.DISABLED
        )
        self.stop_apply_button.grid(row=0, column=1, padx=(0, 10))
        
        # Progress bar
        self.apply_progress = ttk.Progressbar(control_frame, mode='indeterminate')
        self.apply_progress.grid(row=0, column=2, padx=(0, 10))
        
        # Results display
        results_frame = ttk.LabelFrame(apply_frame, text="Application Results", padding="10")
        results_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0), padx=10)
        
        # Configure grid weights
        apply_frame.columnconfigure(0, weight=1)
        apply_frame.rowconfigure(2, weight=1)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(1, weight=1)
        
        # Results treeview
        columns = ('Job Title', 'Company', 'Platform', 'Status', 'Timestamp')
        self.applications_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.applications_tree.heading(col, text=col)
            self.applications_tree.column(col, width=150)
        
        # Scrollbars
        apply_scrollbar_y = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.applications_tree.yview)
        apply_scrollbar_x = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL, command=self.applications_tree.xview)
        self.applications_tree.configure(yscrollcommand=apply_scrollbar_y.set, xscrollcommand=apply_scrollbar_x.set)
        
        # Grid treeview and scrollbars
        self.applications_tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        apply_scrollbar_y.grid(row=1, column=1, sticky=(tk.N, tk.S))
        apply_scrollbar_x.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        # Results summary
        self.apply_summary = ttk.Label(results_frame, text="No applications submitted yet")
        self.apply_summary.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
    
    def create_dashboard_tab(self, notebook):
        """Create the dashboard tab."""
        dashboard_frame = ttk.Frame(notebook)
        notebook.add(dashboard_frame, text="📊 Dashboard")
        
        # Statistics
        stats_frame = ttk.LabelFrame(dashboard_frame, text="Statistics", padding="10")
        stats_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10), padx=10)
        
        # Stats grid
        self.stats_labels = {}
        stats = [
            ('Total Jobs Found', '0'),
            ('Resumes Customized', '0'),
            ('Applications Submitted', '0'),
            ('Success Rate', '0%')
        ]
        
        for i, (label, value) in enumerate(stats):
            ttk.Label(stats_frame, text=label + ":", style='Header.TLabel').grid(row=i//2, column=(i%2)*2, sticky=tk.W, pady=5, padx=(0, 10))
            self.stats_labels[label] = ttk.Label(stats_frame, text=value, style='Title.TLabel')
            self.stats_labels[label].grid(row=i//2, column=(i%2)*2+1, sticky=tk.W, pady=5)
        
        # Recent activity
        activity_frame = ttk.LabelFrame(dashboard_frame, text="Recent Activity", padding="10")
        activity_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0), padx=10)
        
        # Configure grid weights
        dashboard_frame.columnconfigure(0, weight=1)
        dashboard_frame.rowconfigure(1, weight=1)
        activity_frame.columnconfigure(0, weight=1)
        activity_frame.rowconfigure(1, weight=1)
        
        # Activity log
        self.activity_log = scrolledtext.ScrolledText(activity_frame, height=20, width=80)
        self.activity_log.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Add initial activity
        self.log_activity("System initialized and ready")
    
    def browse_template(self):
        """Browse for resume template file."""
        filename = filedialog.askopenfilename(
            title="Select Resume Template",
            filetypes=[("JSON files", "*.json"), ("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.template_path_var.set(filename)
    
    def browse_resume_dir(self):
        """Browse for resume directory."""
        directory = filedialog.askdirectory(title="Select Resume Directory")
        if directory:
            self.resume_dir_var.set(directory + "/")
    
    def start_scraping(self):
        """Start the job scraping process."""
        if not MODULES_AVAILABLE:
            messagebox.showerror("Error", "Scraping modules not available")
            return
        
        # Get search parameters
        keywords = self.keywords_var.get()
        location = self.location_var.get()
        selected_platforms = [p for p, var in self.platform_vars.items() if var.get()]
        
        if not keywords or not location or not selected_platforms:
            messagebox.showwarning("Warning", "Please fill in all required fields")
            return
        
        # Update UI
        self.scrape_button.config(state=tk.DISABLED)
        self.stop_scraping_button.config(state=tk.NORMAL)
        self.scraping_progress.start()
        self.status_var.set("Scraping jobs...")
        
        # Start scraping in background thread
        thread = threading.Thread(target=self._scrape_jobs, args=(keywords, location, selected_platforms))
        thread.daemon = True
        thread.start()
    
    def _scrape_jobs(self, keywords, location, platforms):
        """Scrape jobs in background thread."""
        try:
            self.scraper = MultiPlatformJobScraper()
            
            # Configure search parameters
            search_params = {
                'keywords': keywords,
                'location': location,
                'remote': False
            }
            
            # Scrape selected platforms
            all_jobs = {}
            for platform in platforms:
                try:
                    self.root.after(0, lambda: self.status_var.set(f"Scraping {platform.title()}..."))
                    jobs = self.scraper.scrape_platform(platform, search_params)
                    all_jobs[platform] = jobs
                    
                    # Update UI with results
                    self.root.after(0, lambda p=platform, j=jobs: self._update_jobs_display(p, j))
                    
                except Exception as e:
                    self.root.after(0, lambda: self.log_activity(f"Error scraping {platform}: {e}"))
            
            # Save results
            self.scraped_jobs = all_jobs
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"scraped_jobs_{timestamp}.json"
            self.scraper.save_results(all_jobs, output_file)
            
            # Update UI
            total_jobs = sum(len(jobs) for jobs in all_jobs.values())
            self.root.after(0, lambda: self._scraping_completed(total_jobs, output_file))
            
        except Exception as e:
            self.root.after(0, lambda: self._scraping_error(str(e)))
    
    def _update_jobs_display(self, platform, jobs):
        """Update the jobs display with new results."""
        # Clear existing items for this platform
        for item in self.jobs_tree.get_children():
            if self.jobs_tree.item(item)['values'][0] == platform.title():
                self.jobs_tree.delete(item)
        
        # Add new jobs
        for job in jobs:
            values = (
                platform.title(),
                job.get('company', 'Unknown'),
                job.get('title', 'Unknown'),
                job.get('location', 'Unknown'),
                job.get('url', 'Unknown')
            )
            self.jobs_tree.insert('', 'end', values=values)
        
        # Update summary
        total_jobs = len(self.jobs_tree.get_children())
        self.scraping_summary.config(text=f"Total jobs found: {total_jobs}")
        
        # Update dashboard stats
        self.stats_labels['Total Jobs Found'].config(text=str(total_jobs))
    
    def _scraping_completed(self, total_jobs, output_file):
        """Handle scraping completion."""
        self.scraping_progress.stop()
        self.scrape_button.config(state=tk.NORMAL)
        self.stop_scraping_button.config(state=tk.DISABLED)
        self.status_var.set(f"Scraping completed! Found {total_jobs} jobs. Saved to {output_file}")
        self.log_activity(f"Job scraping completed: {total_jobs} jobs found")
    
    def _scraping_error(self, error):
        """Handle scraping error."""
        self.scraping_progress.stop()
        self.scrape_button.config(state=tk.NORMAL)
        self.stop_scraping_button.config(state=tk.DISABLED)
        self.status_var.set(f"Scraping failed: {error}")
        self.log_activity(f"Scraping error: {error}")
        messagebox.showerror("Scraping Error", f"An error occurred during scraping:\n{error}")
    
    def stop_scraping(self):
        """Stop the scraping process."""
        if self.scraper:
            # Note: This is a simplified stop - in a real implementation,
            # you'd want to implement proper cancellation
            self.status_var.set("Scraping stopped by user")
            self.scraping_progress.stop()
            self.scrape_button.config(state=tk.NORMAL)
            self.stop_scraping_button.config(state=tk.DISABLED)
    
    def start_resume_customization(self):
        """Start the resume customization process."""
        if not self.scraped_jobs:
            messagebox.showwarning("Warning", "Please scrape jobs first")
            return
        
        # Update UI
        self.customize_button.config(state=tk.DISABLED)
        self.resume_progress.start()
        self.status_var.set("Customizing resumes...")
        
        # Start customization in background thread
        thread = threading.Thread(target=self._customize_resumes)
        thread.daemon = True
        thread.start()
    
    def _customize_resumes(self):
        """Customize resumes in background thread."""
        try:
            self.resume_editor = ResumeEditor(self.template_path_var.get() if self.template_path_var.get() else None)
            
            total_jobs = sum(len(jobs) for jobs in self.scraped_jobs.values())
            processed = 0
            
            for platform, jobs in self.scraped_jobs.items():
                for job in jobs:
                    try:
                        # Update status
                        self.root.after(0, lambda: self.status_var.set(f"Customizing resume for {job.get('title', 'Unknown')}"))
                        
                        # Customize resume
                        customized_resume = self.resume_editor.customize_resume(job, "Sample job description")
                        
                        # Save resume
                        company_name = job.get('company', 'Unknown').replace(' ', '_')
                        output_path = f"customized_resumes/{company_name}_resume.txt"
                        self.resume_editor.save_resume(customized_resume, output_path)
                        
                        # Update UI
                        self.root.after(0, lambda j=job, p=output_path: self._update_resumes_display(j, p, "Completed"))
                        
                        processed += 1
                        
                    except Exception as e:
                        self.root.after(0, lambda j=job, e=str(e): self._update_resumes_display(j, "Error", f"Failed: {e}"))
            
            # Update dashboard
            self.root.after(0, lambda: self.stats_labels['Resumes Customized'].config(text=str(processed)))
            self.root.after(0, lambda: self._resume_customization_completed(processed))
            
        except Exception as e:
            self.root.after(0, lambda: self._resume_customization_error(str(e)))
    
    def _update_resumes_display(self, job, resume_file, status):
        """Update the resumes display."""
        values = (
            job.get('title', 'Unknown'),
            job.get('company', 'Unknown'),
            resume_file,
            status
        )
        self.resumes_tree.insert('', 'end', values=values)
        
        # Update summary
        total_resumes = len(self.resumes_tree.get_children())
        self.resume_summary.config(text=f"Total resumes customized: {total_resumes}")
    
    def _resume_customization_completed(self, total_resumes):
        """Handle resume customization completion."""
        self.resume_progress.stop()
        self.customize_button.config(state=tk.NORMAL)
        self.status_var.set(f"Resume customization completed! {total_resumes} resumes created")
        self.log_activity(f"Resume customization completed: {total_resumes} resumes")
    
    def _resume_customization_error(self, error):
        """Handle resume customization error."""
        self.resume_progress.stop()
        self.customize_button.config(state=tk.NORMAL)
        self.status_var.set(f"Resume customization failed: {error}")
        self.log_activity(f"Resume customization error: {error}")
        messagebox.showerror("Customization Error", f"An error occurred during resume customization:\n{error}")
    
    def start_job_applications(self):
        """Start the job application process."""
        if not self.scraped_jobs:
            messagebox.showwarning("Warning", "Please scrape jobs first")
            return
        
        # Update UI
        self.apply_button.config(state=tk.DISABLED)
        self.stop_apply_button.config(state=tk.NORMAL)
        self.apply_progress.start()
        self.status_var.set("Submitting job applications...")
        
        # Start applications in background thread
        thread = threading.Thread(target=self._submit_applications)
        thread.daemon = True
        thread.start()
    
    def _submit_applications(self):
        """Submit job applications in background thread."""
        try:
            self.applicator = JobApplicator(headless=True)
            
            # Prepare jobs list
            all_jobs = []
            for platform, jobs in self.scraped_jobs.items():
                for job in jobs:
                    job['platform'] = platform
                    all_jobs.append(job)
            
            # Submit applications
            total_jobs = len(all_jobs)
            for i, job in enumerate(all_jobs):
                try:
                    # Update status
                    self.root.after(0, lambda: self.status_var.set(f"Applying to job {i+1}/{total_jobs}: {job.get('title', 'Unknown')}"))
                    
                    # Find corresponding resume
                    company_name = job.get('company', 'Unknown').replace(' ', '_')
                    resume_path = f"customized_resumes/{company_name}_resume.txt"
                    
                    if os.path.exists(resume_path):
                        # Submit application
                        success = self.applicator.apply_to_job(job, resume_path)
                        status = "Submitted" if success else "Failed"
                    else:
                        status = "No Resume"
                    
                    # Update UI
                    self.root.after(0, lambda j=job, s=status: self._update_applications_display(j, s))
                    
                except Exception as e:
                    self.root.after(0, lambda j=job, e=str(e): self._update_applications_display(j, f"Error: {e}"))
            
            # Update dashboard
            successful = len([item for item in self.applications_tree.get_children() if "Submitted" in self.applications_tree.item(item)['values']])
            self.root.after(0, lambda: self.stats_labels['Applications Submitted'].config(text=str(successful)))
            self.root.after(0, lambda: self._applications_completed(successful, total_jobs))
            
        except Exception as e:
            self.root.after(0, lambda: self._applications_error(str(e)))
    
    def _update_applications_display(self, job, status):
        """Update the applications display."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        values = (
            job.get('title', 'Unknown'),
            job.get('company', 'Unknown'),
            job.get('platform', 'Unknown').title(),
            status,
            timestamp
        )
        self.applications_tree.insert('', 'end', values=values)
        
        # Update summary
        total_applications = len(self.applications_tree.get_children())
        self.apply_summary.config(text=f"Total applications: {total_applications}")
    
    def _applications_completed(self, successful, total):
        """Handle applications completion."""
        self.apply_progress.stop()
        self.apply_button.config(state=tk.NORMAL)
        self.stop_apply_button.config(state=tk.DISABLED)
        
        success_rate = (successful / total * 100) if total > 0 else 0
        self.status_var.set(f"Applications completed! {successful}/{total} successful ({success_rate:.1f}%)")
        
        # Update dashboard
        self.stats_labels['Success Rate'].config(text=f"{success_rate:.1f}%")
        self.log_activity(f"Job applications completed: {successful}/{total} successful")
    
    def _applications_error(self, error):
        """Handle applications error."""
        self.apply_progress.stop()
        self.apply_button.config(state=tk.NORMAL)
        self.stop_apply_button.config(state=tk.DISABLED)
        self.status_var.set(f"Applications failed: {error}")
        self.log_activity(f"Applications error: {error}")
        messagebox.showerror("Application Error", f"An error occurred during job applications:\n{error}")
    
    def stop_job_applications(self):
        """Stop the job application process."""
        if self.applicator:
            self.status_var.set("Applications stopped by user")
            self.apply_progress.stop()
            self.apply_button.config(state=tk.NORMAL)
            self.stop_apply_button.config(state=tk.DISABLED)
    
    def log_activity(self, message):
        """Log activity to the dashboard."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.activity_log.insert(tk.END, log_entry)
        self.activity_log.see(tk.END)


def main():
    """Main function to run the GUI."""
    root = tk.Tk()
    app = JobAutomationGUI(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main() 