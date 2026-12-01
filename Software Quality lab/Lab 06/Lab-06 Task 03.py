import unittest
import time
from selenium import webdriver

class WebTest(unittest.TestCase):

    def setUp(self):
        self.browser = webdriver.Chrome()
        self.browser.maximize_window()

    def test_google_page(self):
        self.browser.get("https://www.google.com")

        self.assertEqual(
            self.browser.title,
            "Incorrect Page Title"
        )

    def tearDown(self):
        if hasattr(self, "_outcome"):
            test_result = self._outcome.result

            if test_result.failures or test_result.errors:
                current_time = time.strftime("%Y%m%d_%H%M%S")
                image_name = "test_error_" + current_time + ".png"

                self.browser.save_screenshot(image_name)

                print("Screenshot captured:", image_name)

        self.browser.quit()


if __name__ == "__main__":
    unittest.main()