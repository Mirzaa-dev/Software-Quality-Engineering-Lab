from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

driver.find_element(By.ID, "promtButton").click()

wait = WebDriverWait(driver, 10)
alert = wait.until(EC.alert_is_present())

name = "Ibtisam"
print("Prompt Message:", alert.text)

alert.send_keys(name)
alert.accept()

result = driver.find_element(By.ID, "promptResult").text
print("Response:", result)

assert name in result
print("Verification: Name found successfully!")

driver.quit()