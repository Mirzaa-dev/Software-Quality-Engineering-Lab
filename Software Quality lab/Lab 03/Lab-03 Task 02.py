
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/automation-practice-form")

male = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//label[@for='gender-radio-1']"))
)

female = driver.find_element(By.XPATH, "//label[@for='gender-radio-2']")
other = driver.find_element(By.XPATH, "//label[@for='gender-radio-3']")

print("Available Gender Options: Male, Female, Other")

male.click()

male_radio = driver.find_element(By.ID, "gender-radio-1")
female_radio = driver.find_element(By.ID, "gender-radio-2")
other_radio = driver.find_element(By.ID, "gender-radio-3")

print("After selecting Male:")
print("Male Selected:", male_radio.is_selected())
print("Female Selected:", female_radio.is_selected())
print("Other Selected:", other_radio.is_selected())

female.click()

print("After selecting Female:")
print("Male Selected:", male_radio.is_selected())
print("Female Selected:", female_radio.is_selected())
print("Other Selected:", other_radio.is_selected())

if female_radio.is_selected() and not male_radio.is_selected() and not other_radio.is_selected():
    print("Test Passed: Only one radio button is selected")
else:
    print("Test Failed: Radio button selection is incorrect")

driver.quit()
