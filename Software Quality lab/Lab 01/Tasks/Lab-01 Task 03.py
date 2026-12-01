from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://github.com/")
time.sleep(5) 


title_before = driver.title
print("Before refresh:", title_before)


driver.refresh()
time.sleep(2) 

title_after = driver.title
print("After refresh:", title_after)

driver.quit()