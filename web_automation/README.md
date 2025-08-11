### Automated Test Cases
- **Login Test**: Verifies successful login with valid credentials
- **Company Creation Test**: Creates a new company with static test data
- **Company Verification Test**: Verifies company data matches input (partial implementation)

## Prerequisites

Python 3.8+
Browser Google Chrome
Internet

## Installation & Setup

1. **Install Python dependencies:**
   virtual environment (opsional):
   `python -m venv venv`
   `venv\Scripts\activate`
   pip install -r requirements.txt

2. **Install ChromeDriver** 

## Running Tests

### Run All Tests
```bash
cd web_automation
python -m pytest tests/ -v --alluredir=allure-results
```

### Run Specific Test Files
```bash
# Login tests only
python -m pytest tests/test_TC1login -v --alluredir=allure-results

# Company tests only
python -m pytest tests/test_TC2TC3company -v --alluredir=allure-results
```

## Generating Allure Reports

### Serve Report Locally
```bash
allure serve allure-results
```

This will start a local server and automatically open the report in your browser.