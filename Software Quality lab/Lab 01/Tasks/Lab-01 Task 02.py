from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://github.com/")
time.sleep(5)

driver.get("https://pk.linkedin.com")
time.sleep(5)

driver.get("https://flowcv.com/")
time.sleep(5)

driver.back()
time.sleep(1)
driver.back()
time.sleep(1)

print("After 2 Back operations:", driver.title)

driver.forward()
time.sleep(1)

print("After Forward operation:",driver.title)

driver.quit()