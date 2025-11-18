import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def browser(request):
    url = request.param
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get(url)
    driver.maximize_window()
    time.sleep(3)
    yield driver
    driver.quit()

@pytest.mark.parametrize("browser", ["https://www.google.com", "https://www.bing.com"],indirect=True)
def test_check(browser):
    driver = browser
    title = driver.title.lower()
    if 'google' in title:
        print(f"Successfully loaded {driver.title}")
        assert "google" in title
    elif 'bing' in title:
        print(f"Successfully loaded {driver.title}")
        assert "bing" in title
    else:
        print(f"The URL passed in Invalid : {driver.title}")
    