from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.find_element(By.ID, "confirmButton").click()
alert = wait.until(EC.alert_is_present())
alert.accept()

accept_result = driver.find_element(By.ID, "confirmResult").text
print("After Accept:", accept_result)

driver.find_element(By.ID, "confirmButton").click()
alert = wait.until(EC.alert_is_present())
alert.dismiss()

dismiss_result = driver.find_element(By.ID, "confirmResult").text
print("After Dismiss:", dismiss_result)

driver.quit()