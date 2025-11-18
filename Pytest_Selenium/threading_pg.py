#Open URL concurrently with google browser 
import threading 
import time 
from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager 


def open_page(url):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install())) 
    driver.get(url) 
    time.sleep(2) 
    driver.maximize_window() 
    print(f"Opened {url}") 
    time.sleep(2) 
    driver.quit() 

t1 = threading.Thread(target=open_page, args=("https://the-internet.herokuapp.com/",)) 
t2 = threading.Thread(target=open_page, args=("https://www.python.org/",)) 

t1.start() 
t2.start() 
t1.join() 
t2.join() 
print("Both browser sessions finished.") 