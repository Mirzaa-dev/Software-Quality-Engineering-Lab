from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
browser.maximize_window()

browser.get("https://www.python.org")

section = browser.find_element(By.ID, "touchnav-wrapper")

section.screenshot("python_header.png")

print("Python header image captured successfully.")

browser.quit()