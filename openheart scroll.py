from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver=webdriver.Chrome()

driver.get("http://127.0.0.1:8000/")

driver.maximize_window()

time.sleep(5)

driver.execute_script("window.scrollTo(0,800)")
time.sleep(3)

driver.quit()

