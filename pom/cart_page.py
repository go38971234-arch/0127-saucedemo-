from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def remove_backpack(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "remove-sauce-labs-backpack"))).click()

    def remove_bike_light(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "remove-sauce-labs-bike-light"))).click()

    def is_cart_empty(self):
        badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        return len(badges) == 0
