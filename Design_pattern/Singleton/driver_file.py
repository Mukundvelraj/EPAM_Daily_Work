from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
class DriverManager:
    __driver = None

    def get_driver():
        if DriverManager.__driver is None:
            service = Service(ChromeDriverManager().install())
            DriverManager.__driver = webdriver.Chrome(service=service)
            DriverManager.__driver.maximize_window()
            DriverManager.__driver.get("https://www.saucedemo.com/")
            print("Swag opened successfully")
        return DriverManager.__driver
    
    @staticmethod
    def close_driver():
        if DriverManager.__driver is not None:
            DriverManager.__driver.quit()
            DriverManager.__driver = None
            print("Browser closed")


