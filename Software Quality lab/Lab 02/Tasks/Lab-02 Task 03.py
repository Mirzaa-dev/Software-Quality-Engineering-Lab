from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")

cell = driver.find_element(
    By.XPATH, "//table[@name='BookTable']//tr[3]/td[2]"
)

print("Cell text:", cell.text)

driver.quit()