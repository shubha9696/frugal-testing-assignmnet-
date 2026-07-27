# Intelligent Registration System & Test Automation Suite

A modern, responsive client-side web application featuring complex form validation and an automated test suite designed for the Frugal Testing evaluation.

## 🚀 Live Demo
You can view and test the live form here: **[frugal-testing-assignment.vercel.app](https://frugal-testing-assignment.vercel.app)**

## ✨ Project Components

### 1. Interactive Registration Form
- **Real-time Client-side Validation:** Validates form inputs (name, email, age, password strength, etc.) instantly using custom Javascript regex checks and events.
- **Responsive Web Design:** Fully fluid glassmorphic layout styled with custom CSS properties, ensuring standard grid displays on mobile, tablet, and desktop viewports.
- **Success & Failure States:** Interactive states showing success notifications or general error lists.

### 2. Selenium Test Automation (`test_automation.py`)
- **Automated Validation Testing:** Uses Selenium WebDriver in Python to test multiple registration scenarios.
- **Edge-case Test Cases:** Automated inputs testing minimum/maximum length constraints, invalid formats, password mismatches, and success submittals.
- **Reporting:** Automatic screenshot capture of test outcomes and print logs summarizing test results.

## 🛠️ Tech Stack
- **Frontend:** HTML5, CSS3 (Vanilla), JavaScript (ES6+)
- **Test Automation:** Python, Selenium WebDriver

## 📦 Getting Started

### Running the Frontend Locally
Just open `registration.html` (or `index.html`) in any modern web browser.

### Running the Test Automation Suite
1. Ensure you have **Python 3.8+** installed.
2. Install Selenium:
   ```bash
   pip install selenium
   ```
3. Ensure you have the appropriate WebDriver (e.g. ChromeDriver) installed on your system.
4. Run the script:
   ```bash
   python test_automation.py
   ```
