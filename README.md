OrangeHRM Automation Framework 

**Project Overview**
This project is a Selenium-based automation testing framework developed for the OrangeHRM application.
The framework is built using Python, Pytest, and Page Object Model (POM) principles, and it supports both HTML and Allure reports for test execution results.

**Tech Stack**

    Python 3.x
    
    Selenium WebDriver
    
    Pytest
    
    Pytest-HTML
    
    Allure Reports
    
    WebDriver Manager
    
    Page Object Model (POM)

**Project Structure**
`Orange_hrm/
│
├── config/
│   └── config.py               # Application configuration (URL, credentials, etc.)
│
├── logs/
│   └── test.log                # Execution logs
│
├── pages/
│   └── login_page.py           # Page Object Model classes
│
├── reports/
│   ├── html/
│   │   └── pytest_report.html  # Pytest HTML report
│   └── allure/
│       ├── results/            # Allure raw results
│       └── report/             # Generated Allure HTML report
│
├── screenshots/
│   └── failed_tests/           # Screenshots captured on test failure
│
├── tests/
│   └── test_login.py           # Test cases
│
├── utils/
│   ├── __init__.py
│   ├── driver.py               # WebDriver initialization
│   ├── logger.py               # Logging configuration
│   ├── waits.py                # Explicit wait utilities
│   ├── screenshots.py          # Screenshot utility
│   └── excel_read.py           # Excel data reader
│
├── conftest.py                 # Pytest fixtures & hooks
├── pytest.ini                  # Pytest configuration (reports, verbosity, options)
├── requirements.txt            # Project dependencies
├── README.md                   # Project documentation
└── Test_login_data.xlsx        # Test data (Excel)`

**Setup Instructions**

1. Clone the Repository

   git clone <repository_url>

2. Create & Activate Virtual Environment

   python -m venv .venv

   .venv\Scripts\activate # Windows

3. Install Dependencies

   pip install -r requirements.txt

**How to run tests**

1. Run all tests

   `pytest`

2. Run a specific test file

   `   pytest Test_cases/test_login.py`

**Test Reports**

1. HTML Report (Pytest-HTML)

    Generated automatically after test execution:
    
    reports/html/pytest_report.html
2. Allure Report

    Allure generates raw results during execution. To generate the HTML report:

    `allure generate reports/allure/results -o reports/allure/report --clean
     allure open reports/allure/report`

**Screenshots**

Screenshots are automatically captured on test failure and stored in:
    
    `screenshots/
    `

**Logging**

Execution logs are stored in:

    `logs/test.log

**Pytest Configuration**

Global Pytest configurations are maintained in pytest.ini, including:

HTML report generation

Allure results directory

Verbose output

Print statement visibility