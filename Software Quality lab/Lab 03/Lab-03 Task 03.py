
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

driver.get("https://demoqa.com/select-menu")

dropdown_element = driver.find_element(By.ID, "oldSelectMenu")
dropdown = Select(dropdown_element)

dropdown.select_by_visible_text("Blue")
print("Selected by Text:", dropdown.first_selected_option.text)

dropdown.select_by_index(2)
print("Selected by Index:", dropdown.first_selected_option.text)

dropdown.select_by_value("4")
print("Selected by Value:", dropdown.first_selected_option.text)

driver.quit()
