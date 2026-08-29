import re
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import SuccessfullOrder as SuccessOrderLocators
 
 
class SuccessOrderPage:
    def __init__(self, driver):
        self.driver = driver
 
    def is_displayed(self, timeout: int = 10) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: "Заказ оформлен" in d.find_element(*SuccessOrderLocators.header).text
            )
            return True
        except Exception:
            return False
 
    def get_order_number(self) -> str:
        text = self.driver.find_element(*SuccessOrderLocators.order_number_text).text
        match = re.search(r"\d+", text)
        return match.group() if match else None
 
    def click_view_status(self):
        self.driver.find_element(*SuccessOrderLocators.view_status_button).click()