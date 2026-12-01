from selenium import webdriver
import time 

driver = webdriver.Chrome()
driver.get("https://github.com/")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(5)

driver.get("https://pk.linkedin.com/")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(5)

driver.get("https://flowcv.com/")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(5)

driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("Title after back:", driver.title)

driver.forward()
time.sleep(2)
print("Title after forward:", driver.title)

driver.quit()