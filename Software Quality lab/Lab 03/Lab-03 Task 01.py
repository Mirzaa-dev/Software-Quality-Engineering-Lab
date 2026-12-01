from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/checkboxes")

time.sleep(2)

checkbox = driver.find_element(By.XPATH, "//input[1]")

initial_state = checkbox.is_selected()
print("Initial State:", initial_state)

checkbox.click()

new_state = checkbox.is_selected()
print("New State:", new_state)

checkbox.click()

final_state = checkbox.is_selected()
print("Final State:", final_state)

if new_state != initial_state and final_state == initial_state:
    print("Test Passed: Checkbox state verified successfully")
else:
    print("Test Failed: Checkbox state verification failed")

driver.quit()