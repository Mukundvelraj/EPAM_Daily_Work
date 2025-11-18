import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from openpyxl import load_workbook
import os
import time

print("The File is present in the folder : ", os.path.exists("C:/Users/MukundVelraj/Desktop/EPAM_Practice_Program/Python_question/test_data_DDT.xlsx"))

def excel_data():
    wb = load_workbook("C:/Users/MukundVelraj/Desktop/EPAM_Practice_Program/Python_question/test_data_DDT.xlsx")
    sheet = wb.active
    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        username, password = row
        if username and password:
            data.append((username, password))
    return data

@pytest.mark.parametrize("username,password",excel_data())
def test_login(username,password):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    url = "https://www.saucedemo.com/"
    driver.maximize_window()
    wait = WebDriverWait(driver, 5)

    if not username or not password:
        print("Skipping empty row in Excel")

    try:
        driver.get(url)
        wait.until(EC.presence_of_element_located((By.ID, "login-button")))

        element_username = wait.until(EC.element_to_be_clickable((By.ID, "user-name")))
        element_username.clear()
        element_username.send_keys(username)
        element_password = wait.until(EC.element_to_be_clickable((By.ID, "password")))
        element_password.clear()
        element_password.send_keys(password)

        login_btn = wait.until(EC.element_to_be_clickable((By.ID, "login-button")))
        login_btn.click()
        time.sleep(2)
        try:
            error_box = driver.find_element(By.XPATH, "//h3[@data-test='error']")
            if error_box.is_displayed():
                print(f"{username} not able to login to the page")
                time.sleep(2)
                driver.find_element(By.ID, "user-name").clear()
                driver.find_element(By.ID, "password").clear()
                driver.quit()
        except:
            pass
            print(f"{username} logged in successfully")

            burger_btn = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
            burger_btn.click()
            time.sleep(2)

            logout = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
            logout.click()
            time.sleep(2)

            log_assert = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "login_logo")))
            assert log_assert.is_displayed(), f"Logout not successful for {username}"
            print(f"The {username} able to logout from the Dashboard")

    except Exception as e:
        print(f"Unexpected error for {username}: {e}")

    driver.quit()

