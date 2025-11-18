import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as Ec
from openpyxl import load_workbook
import os
import time

@pytest.fixture
def browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.mark.parametrize("url,element_id",[("https://www.python.org", "//input[contains(@id,'id-search-field')]"), ("https://www.selenium.dev", "//ul[contains(@class,'navbar-nav mr-4 mb-2 mb-lg-0 ps-4 ps-lg-2')]")])
def test_elements(browser,url,element_id):
    driver = browser
    driver.get(url)
    wait = WebDriverWait(driver,10)
    element = wait.until(Ec.presence_of_element_located((By.XPATH,element_id)))
    assert element.is_displayed(), f"Not able to locate the element in the {url}"

    if url == "https://www.python.org":
        print(f"Asserition completed for Seach Bar")
    elif url == "https://www.selenium.dev":
        print(f"Asserition completed for Navigation Bar")
    else:
        print(f"Enter the Valid url - {url}")
