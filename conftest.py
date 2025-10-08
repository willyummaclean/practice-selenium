import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

@pytest.fixture
def browser():
    """Setup and teardown for Chrome browser"""
    chrome_options = Options()
    # chrome_options.add_argument('--headless')  # Uncomment to run without opening browser
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)  # Wait up to 10 seconds for elements
    
    yield driver
    
    driver.quit()

@pytest.fixture
def base_url():
    """Base URL for the practice journal app"""
    return "http://localhost:3000"

@pytest.fixture
def logged_in_browser(browser, base_url):
    """Browser that's already logged in"""
    browser.get(base_url)
    
    # Login
    browser.find_element(By.CSS_SELECTOR, "input[type='email']").send_keys("sonywelkman@gmail.com")
    browser.find_element(By.CSS_SELECTOR, "button[id='login']").click()
    
    # Wait for redirect/login to complete
    browser.implicitly_wait(2)  # Give it a moment to process
    
    return browser