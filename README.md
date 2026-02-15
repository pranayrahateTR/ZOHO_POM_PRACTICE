# Zoho Test Automation Framework

A comprehensive test automation framework for Zoho applications built with **Playwright** and **Python**, implementing the **Page Object Model (POM)** design pattern.

## 🚀 Features

- **Page Object Model (POM)** design pattern for better maintainability
- **Playwright** for fast, reliable browser automation
- **Pytest** framework for test execution and fixtures
- **Allure Reports** for detailed test reporting
- **Data-driven testing** with Excel integration
- **Configuration management** with INI files
- **Automatic screenshot capture** on test failures
- **Custom logging** utilities
- **Cross-browser support** (Chromium, Edge)

## 📁 Project Structure

```
ZohoPOM/
├── pages/                      # Page Object Model classes
│   ├── loginpage.py           # Login page objects
│   ├── homepage.py            # Home page objects
│   ├── crmpage.py             # CRM page objects
│   ├── calendar_page.py       # Calendar page objects
│   ├── All_apps_Page.py       # All apps page objects
│   └── basepage.py            # Base page with common methods
├── testcases/                 # Test cases
│   ├── conftest.py            # Pytest fixtures and hooks
│   ├── BaseTest.py            # Base test class
│   └── logintest.py           # Login test cases
├── utilities/                 # Utility modules
│   ├── configReader.py        # Configuration file reader
│   ├── excel_util.py          # Excel data handler
│   ├── dataProvider.py        # Test data provider
│   ├── generate_log.py        # Logging utility
│   └── read_configfile.py     # Config file parser
├── ConfigurationData/         # Configuration files
│   └── conf.ini               # Application configuration
├── exceldata/                 # Test data files
│   └── testdata.xlsx          # Excel test data
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🛠️ Prerequisites

- **Python 3.8+** installed on your system
- **Git** for version control
- **Microsoft Edge** or **Chromium** browser

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/pranayrahateTR/ZOHO_POM_PRACTICE.git
   cd ZOHO_POM_PRACTICE
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Install Playwright browsers**
   ```bash
   playwright install
   ```

## 🔧 Configuration

1. **Update test configuration** in `ConfigurationData/conf.ini`:
   ```ini
   [basic info]
   testsiteurl = https://your-zoho-url.com
   browser = edge
   ```

2. **Update test data** in `exceldata/testdata.xlsx` with your test credentials and data

## 🧪 Running Tests

### Run all tests
```bash
pytest testcases/
```

### Run specific test file
```bash
pytest testcases/logintest.py
```

### Run with verbose output
```bash
pytest testcases/ -v
```

### Run with Allure reporting
```bash
pytest testcases/ --alluredir=allure-results
allure serve allure-results
```

### Run in headless mode
Update `conftest.py` to set `headless=True` in the browser fixture

## 📊 Test Reports

- **Screenshots**: Failed test screenshots are saved in `screenshot/` directory
- **Allure Reports**: Generate detailed HTML reports with `allure serve allure-results`
- **Logs**: Test execution logs are stored in `logs/` directory

## 🎯 Key Components

### Page Objects
All page classes inherit from `BasePage` which provides common methods:
- `click()` - Click on elements
- `type()` - Enter text in fields
- `wait()` - Wait for elements
- Element locators are managed centrally

### Fixtures (conftest.py)
- `browser` - Browser instance setup
- `page` - Page context for each test
- `setup_function` - Navigates to base URL before each test
- `capture_screenshot_on_failure` - Captures screenshot on test failure
- `set_default_timeout` - Sets default timeout (300 seconds)

### Data-Driven Testing
Test data is managed through:
- Excel files (`exceldata/testdata.xlsx`)
- Configuration files (`ConfigurationData/conf.ini`)
- Data providers in `utilities/dataProvider.py`

## 📝 Writing New Tests

1. **Create a new page object** in `pages/` directory:
   ```python
   from pages.basepage import BasePage

   class NewPage(BasePage):
       def __init__(self, page):
           super().__init__(page)

       def perform_action(self):
           self.click("element_locator")
           return self
   ```

2. **Create a new test** in `testcases/` directory:
   ```python
   import pytest
   from pages.loginpage import LoginPage

   def test_new_feature(page):
       login = LoginPage(page)
       login.doLogin("user@email.com", "password")
       # Add your test steps
   ```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📧 Contact

**Pranay Rahate** - Thomson Reuters

Project Link: [https://github.com/pranayrahateTR/ZOHO_POM_PRACTICE](https://github.com/pranayrahateTR/ZOHO_POM_PRACTICE)

## 📄 License

This project is for internal use and testing purposes.

---

**Note**: Make sure to update credentials and sensitive information in configuration files before running tests. Never commit credentials to version control.
