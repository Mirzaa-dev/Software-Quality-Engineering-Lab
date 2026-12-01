from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

driver.find_element(By.ID, "confirmButton").click()

wait = WebDriverWait(driver, 10)
alert = wait.until(EC.alert_is_present())
print("Alert Message:", alert.text)
alert.dismiss()

result = driver.find_element(By.ID, "confirmResult").text
print("Confirmation Result:", result)

driver.quit()