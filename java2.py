from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

button=driver.find_element(By.XPATH,"//button[text()='Add Element']")

driver.execute_script("arguments[0].click();",button)

time.sleep(3)

driver.quit()