from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

browser = webdriver.Chrome()
browser.maximize_window()

browser.get("https://demoqa.com/dynamic-properties")

wait = WebDriverWait(browser, 10)

enable_button = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)
enable_button.click()
print("Enable After button is now enabled and clicked.")

color_button = wait.until(
    EC.element_to_be_clickable((By.ID, "colorChange"))
)
print("Color Change button is ready to use.")

visible_button = wait.until(
    EC.element_to_be_clickable((By.ID, "visibleAfter"))
)
visible_button.click()
print("Visible After button has been clicked.")

print("Dynamic Properties test completed.")

browser.quit()