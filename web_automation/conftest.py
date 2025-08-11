import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import allure


@pytest.fixture(scope="function")
def driver():
    """Setup and teardown for Chrome WebDriver"""
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # Run in headless mode
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window() 
    driver.implicitly_wait(10)
    
    yield driver
    
    # Teardown
    driver.quit()


@pytest.fixture(scope="session")
def company_test_data():
    """Test data for company creation"""
    return {
        'company_name': 'almos',
        'email': 'almos@gmail.com',
        'phone': '+62865715327',
        'industry_type': 'Retail',
        'company_type': 'Importer/Exporter',
        'language': 'English',
        'street_address': 'Jln ada',
        'country': 'Indonesia',
        'province': 'PAPUA BARAT',
        'city': 'KOTA SORONG',
        'district': 'KLAURUNG',
        'sub_district': 'GIWU',
        'postal_code': '98417',
        'branch_name': 'HQ',
    }


@pytest.fixture(scope="session")
def login_credentials():
    """Login credentials for eSuite"""
    return {
        'email': 'it.qa@edot.id',
        'password': 'it.QA2025'
    }


def pytest_configure(config):
    """Configure pytest with allure"""
    config.addinivalue_line(
        "markers", "login: mark test as login functionality test"
    )
    config.addinivalue_line(
        "markers", "company: mark test as company functionality test"
    )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot to allure report on failure"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        if hasattr(item, "funcargs") and "driver" in item.funcargs:
            driver = item.funcargs["driver"]
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"Failed to take screenshot: {e}")

