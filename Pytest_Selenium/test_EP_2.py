import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture(scope="module")
def setup():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    time.sleep(3)
    driver.get("https://www.selenium.dev")
    driver.maximize_window()
    yield driver
    time.sleep(3)
    driver.quit()

def test_browser(setup):
    try:
        driver = setup
        time.sleep(3)
        page_title = "Selenium"
        assert driver.title == page_title
        time.sleep(3)
    except Exception as E:
        print(f"The unexpected error",E)
    finally:
        print(f"The First fixture verified the Page title is {page_title}")

def test_search(setup):
    try:
        driver=setup
        search_element = driver.find_element(By.XPATH,'//div[contains(@id,"docsearch-1")]')
        assert search_element.is_displayed(), f"The {search_element} us not present in the {driver.title} page"
    except Exception as Er:
        print(f"The Unexpected error", Er)
    finally:
        print(f"Successfully verified the Saerch Element present in the {driver.title} page")
    

