from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

browser = webdriver.Chrome()
browser.maximize_window()

browser.get("https://demoqa.com/dynamic-properties")

start = time.time()

browser.implicitly_wait(10)
browser.find_element(By.ID, "enableAfter")

finish = time.time()

implicit_duration = finish - start

print("Time taken by Implicit Wait:", implicit_duration, "seconds")

browser.get("https://demoqa.com/dynamic-properties")

start = time.time()

explicit_wait = WebDriverWait(browser, 10)

explicit_wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

finish = time.time()

explicit_duration = finish - start

print("Time taken by Explicit Wait:", explicit_duration, "seconds")

browser.quit()