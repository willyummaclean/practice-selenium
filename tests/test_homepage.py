from selenium.webdriver.common.by import By

def test_homepage_after_login(logged_in_browser):
    """Verify homepage shows after login"""
    # Browser is already logged in
    # assert "practice" in logged_in_browser.current_url.lower()
    assert logged_in_browser.find_elements(By.CLASS_NAME, "navbar")


def test_practice_entries_display(logged_in_browser):
    """Verify practice entries visible after login"""
    entries = logged_in_browser.find_elements(By.CLASS_NAME, "block")
    assert len(entries) > 0