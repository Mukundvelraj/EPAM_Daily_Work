from selenium.webdriver.common.by import By

class Locators:
    user_name = (By.XPATH, "//input[@id='user-name']")
    password = (By.XPATH, "//input[@id='password']")
    lng_btn = (By.XPATH, "//input[@id='login-button']")
    open_menu = (By.XPATH, "//button[@id='react-burger-menu-btn']")
    log_out = (By.XPATH, "//a[@id='logout_sidebar_link']")
    error_box = (By.XPATH, "//h3[@data-test='error']")