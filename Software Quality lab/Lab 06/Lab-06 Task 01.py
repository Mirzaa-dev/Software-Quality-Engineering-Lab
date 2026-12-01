from selenium import webdriver

browser = webdriver.Chrome()
browser.maximize_window()

websites = [
    ("https://www.google.com", "google.png"),
    ("https://www.wikipedia.org", "wikipedia.png"),
    ("https://www.python.org", "python.png")
]

for url, filename in websites:
    browser.get(url)
    browser.save_screenshot(filename)
    print(filename, "has been saved successfully.")

browser.quit()