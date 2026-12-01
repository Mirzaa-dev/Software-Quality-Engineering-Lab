from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.find_element(By.ID, "alertButton").click()
alert = wait.until(EC.alert_is_present())
print("Simple Alert:", alert.text)
alert.accept()

driver.find_element(By.ID, "confirmButton").click()
confirm = wait.until(EC.alert_is_present())
print("Confirmation Alert:", confirm.text)
confirm.accept()

driver.find_element(By.ID, "promtButton").click()
prompt = wait.until(EC.alert_is_present())
print("Prompt Alert:", prompt.text)
prompt.send_keys("Ibtisam")
prompt.accept()

driver.quit()