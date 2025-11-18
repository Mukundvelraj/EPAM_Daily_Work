from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

class BrowserFactory:
    def get_browser(browser_name):
        if browser_name.lower() == "chrome":
            service = Service(ChromeDriverManager().install())
            return webdriver.Chrome(service=service)
            time.sleep(5)
        else:
            raise ValueError(f"Browser {browser_name} is not supported for this module")

if __name__ == "__main__":
    driver1 = BrowserFactory.get_browser("Chrome")
    driver1.get("https://www.google.com/")
    print("Chrome Opened")
    time.sleep(15)
    driver1.quit()

    driver2 = BrowserFactory.get_browser("Chrome")
    driver2.get("http://localhost:8080/job/First_CI_Run/configure")
    print(f"The Chrome opened Jenkins Application successfully")
    time.sleep(20)
    driver2.quit()
