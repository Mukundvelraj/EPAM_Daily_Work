from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from singleton_factory import DriverManager
from locator_file import Locators
import time

class Data:
    def __init__(self,browser):
        self.driver = DriverManager.get_driver(browser)
        self.wait = WebDriverWait(self.driver,5)

    def username(self,username):
        name = self.wait.until(EC.element_to_be_clickable(Locators.user_name))
        name.clear()
        name.send_keys(username)
        time.sleep(3)
    
    def password(self,password):
        pwd = self.wait.until(EC.element_to_be_clickable(Locators.password))
        pwd.clear()
        pwd.send_keys(password)
        time.sleep(3)

    def log_in(self):
        self.wait.until(EC.element_to_be_clickable(Locators.lng_btn)).click()
        print(f"User logged in successfully")
        time.sleep(3)
    
    def menu(self):
        self.wait.until(EC.element_to_be_clickable(Locators.open_menu)).click()
        time.sleep(2)
    
    def log_out(self):
        self.wait.until(EC.element_to_be_clickable(Locators.log_out)).click()
        time.sleep(5)
        print("User Logged out successfully")