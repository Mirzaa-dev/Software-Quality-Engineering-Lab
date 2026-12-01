from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://github.com/")
time.sleep(5)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://flowcv.com/")
time.sleep(5)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()
time.sleep(2)
print("After Back ", driver.title)

driver.forward()
time.sleep(2)
print("After Forward", driver.title)

driver.refresh()
time.sleep(2)
print("After Refresh ", driver.title)

driver.quit()