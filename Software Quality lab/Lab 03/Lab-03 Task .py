
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/automation-practice-form")

first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
first_name.send_keys("Ibtisam")

last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Mirza")

email = driver.find_element(By.ID, "userEmail")
email.send_keys("ibtisam@gmail.com")

gender = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
gender.click()

mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("3173471569")

actual_first_name = first_name.get_attribute("value")
actual_last_name = last_name.get_attribute("value")
actual_email = email.get_attribute("value")
actual_mobile = mobile.get_attribute("value")

print("First Name:", actual_first_name)
print("Last Name:", actual_last_name)
print("Email:", actual_email)
print("Mobile:", actual_mobile)

if (
    actual_first_name == "Ibtisam"
    and actual_last_name == "Mirza"
    and actual_email == "ibtisam@gmail.com"
    and actual_mobile == "3173471569"
):
    print("Test Passed: Values entered successfully")
else:
    print("Test Failed: Values not entered successfully")

driver.quit()
