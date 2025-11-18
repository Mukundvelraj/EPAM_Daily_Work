from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from login_page import LoginPage
from excel_load import excel_file

data = excel_file()
for user, pwd in data:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.saucedemo.com/")
    login = LoginPage(driver)
    login.username(user)
    login.password(pwd)

    found = login.login_btn(user)
    if found is False:
        driver.quit()
        continue

    login.burger_btn()
    login.logout()
    driver.quit()
