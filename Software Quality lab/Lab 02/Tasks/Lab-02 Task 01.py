from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

username1 = driver.find_element(By.ID, "user-name")
print("Username located successfully with ID")

username2 = driver.find_element(By.NAME, "user-name")
print("Username located successfully with NAME")

username3 = driver.find_element(By.XPATH, "//input[@id='user-name']")
print("Username located successfully with XPATH")

driver.quit()