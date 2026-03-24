from selenium import webdriver
import time

driver=webdriver.Chrome()
driver.get("https://www.google.com")
driver.execute_script("alert('welcome to selenium javascript execution')")
time.sleep(3)
driver.quit()