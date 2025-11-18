from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

class DriverManager:
    __driver = None
    __used_browser = None

    @staticmethod
    def get_driver(browser_name):
        if DriverManager.__driver is None:
            if browser_name.lower() == "chrome":
                DriverManager.__driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
                DriverManager.__used_browser = "Chrome"

            elif browser_name.lower() == "edge":
                DriverManager.__driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
                DriverManager.__used_browser = "Edge"

            DriverManager.__driver.maximize_window()
            DriverManager.__driver.get("https://www.saucedemo.com/")
        return DriverManager.__driver
    
    @staticmethod
    def close_browser():
        if DriverManager.__driver is not None:
            print(f"{DriverManager.__used_browser} browser used in this module")
            DriverManager.__driver.quit()
            DriverManager.__driver = None
            print(f"Browser {DriverManager.__used_browser} closed successfully")
            
