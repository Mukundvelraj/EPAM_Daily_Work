import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = None

def test_open():
        try:
            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
            url = "https://www.python.org/"
            time.sleep(3)
            driver.get(url)
            driver.maximize_window()
            page_title = driver.title
            assert page_title == "Welcome to Python.org", f"The Page you;re logged-in is wrong"
            time.sleep(5)
        except Exception as E:
            print(f"The unexpected exception")
        finally:
             driver.quit()
             print("Broswer closed")






