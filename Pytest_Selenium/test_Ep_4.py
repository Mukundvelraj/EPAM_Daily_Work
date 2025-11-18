import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

def browser_search(request):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.google.com/")
    wait = WebDriverWait(driver,5)
    driver.maximize_window()
    Element_search = wait.until(EC.element_to_be_clickable((By.XPATH,"//textarea[contains(@class,'gLFyf')]")))
    Element_search.click()
    time.sleep(2)
    Element_search.send_keys(request)
    time.sleep(2)
    Element_search.send_keys(Keys.ENTER)
    time.sleep(2)
    assert request.lower() in driver.title.lower()
    print(f"Search word {request} is loaded & completed the assertion")
    time.sleep(3)
    driver.quit()
    return request

@pytest.mark.parametrize("search_term", ["Python", "Selenium", "Pytest"])
def test_search(search_term):
    result = browser_search(search_term)
    assert result in ["Python", "Selenium", "Pytest"]
    print(f"Pages {search_term} loaded successfully")
