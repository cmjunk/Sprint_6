from locators import AboutRent as AboutRentLocators

class AboutRentPage:
    def __init__(self, driver):
        self.driver = driver

    def select_delivery_date(self, day: str, month_genitive: str, year: str = "2026"):
        self.driver.find_element(*AboutRentLocators.delivery_date_input).click()
        date_locator = AboutRentLocators.get_date_locator(day, month_genitive, year)
        self.driver.find_element(*date_locator).click()

    def select_rental_period(self, period_text: str):
        self.driver.find_element(*AboutRentLocators.rental_period_dropdown).click()
        option_locator = AboutRentLocators.rental_period_option(period_text)
        self.driver.find_element(*option_locator).click()

    def select_color_black(self):
        self.driver.find_element(*AboutRentLocators.scooter_color_black).click()

    def select_color_grey(self):
        self.driver.find_element(*AboutRentLocators.scooter_color_grey).click()

    def fill_comment(self, comment: str):
        self.driver.find_element(*AboutRentLocators.comment_input).send_keys(comment)

    def click_final_order_button(self):
        self.driver.find_element(*AboutRentLocators.final_order_button).click()

    def fill_rental_info(self, day, month_genitive, period_text, color="black", comment=""):
        """Заполняет весь второй шаг формы за один вызов."""
        self.select_delivery_date(day, month_genitive)
        self.select_rental_period(period_text)
        if color == "black":
            self.select_color_black()
        else:
            self.select_color_grey()
        if comment:
            self.fill_comment(comment)