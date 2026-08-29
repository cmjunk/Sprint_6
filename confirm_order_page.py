from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import ConfirmOrder as ConfirmOrderLocators
 
 
class ConfirmOrderPage:
    def __init__(self, driver):
        self.driver = driver
 
    def is_displayed(self, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(ConfirmOrderLocators.confirmation_order)
            )
            return True
        except Exception:
            return False
 
    def click_yes(self):
        self.driver.find_element(*ConfirmOrderLocators.yes_button).click()
 
    def click_no(self):
        self.driver.find_element(*ConfirmOrderLocators.no_button).click()