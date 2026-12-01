from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Number of text fields found:", len(inputs))

for element in inputs:
    print("Input field ID:", element.get_attribute("id"))

driver.quit()