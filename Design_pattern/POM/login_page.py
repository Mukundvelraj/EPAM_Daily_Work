from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locator_file import Locators
from selenium.common.exceptions import TimeoutException
import time

class Driver:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

class LoginPage(Driver):
    def __init__(self, driver):
        super().__init__(driver)

    def username(self,username):
        try:
            username_box = self.wait.until(EC.visibility_of_element_located(Locators.user_name))
            username_box.clear()
            username_box.send_keys(username)
            time.sleep(1)
        except Exception as E:
            print(f"Unexpected error for {username}: {E}")

    def password(self,password):
            password_box = self.wait.until(EC.visibility_of_element_located(Locators.password))
            password_box.clear()
            password_box.send_keys(password)
            time.sleep(1)
    def login_btn(self,username):
            login_btn = self.wait.until(EC.element_to_be_clickable(Locators.lng_btn))
            login_btn.click()
            time.sleep(2)
            try:
                error_msg = self.driver.find_element(*Locators.error_box)
                if error_msg.is_displayed():
                    print(f"Login failed for {username}")
                    return False
            except:
                print(f"Login Success for {username}")
                pass

    def burger_btn(self):
            menu_btn = self.wait.until(EC.element_to_be_clickable(Locators.open_menu))
            menu_btn.click()
            time.sleep(1)
 
    def logout(self):
            logout_btn = self.wait.until(EC.element_to_be_clickable(Locators.log_out))
            logout_btn.click()

