from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from driver_file import DriverManager
from locator_file import Locators
import time

class Driver:
    def __init__(self):
        self.driver = DriverManager.get_driver()
    
    def username(self,usernmae):
        self.usernmae = usernmae
        self.driver.find_element(*Locators.user_name).send_keys(usernmae)
    
    def password(self,pwd):
        self.password = pwd
        self.driver.find_element(*Locators.password).send_keys(pwd)
    
    def login(self,username):
        self.driver.find_element(*Locators.lng_btn).click()
        print(f"{username} logged in successfully")
        time.sleep(4)
    
    def menu(self):
        self.driver.find_element(*Locators.open_menu).click()
        time.sleep(3)
    
    def logout(self):
        self.driver.find_element(*Locators.log_out).click()
        time.sleep(2)
    
    

login_data = Driver()
login_data.username("standard_user")
login_data.password("secret_sauce")
login_data.login("standard_user")
login_data.menu()
login_data.logout()
DriverManager.close_driver()



