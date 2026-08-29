from locators import OrderForm as OrderFormLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OrderFormPage:
    def __init__(self, driver):
        self.driver = driver

    def fill_name(self, name: str):
        self.driver.find_element(*OrderFormLocators.name_input).send_keys(name)

    def fill_surname(self, surname: str):
        self.driver.find_element(*OrderFormLocators.surname_input).send_keys(surname)

    def fill_address(self, address: str):
        self.driver.find_element(*OrderFormLocators.address_input).send_keys(address)

    def select_metro_station(self, station_name: str):
        self.driver.find_element(*OrderFormLocators.metro_station_dropdown).click()
        option_locator = OrderFormLocators.metro_station_option(station_name)
        station_element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(option_locator))
        station_element.click()

    def fill_phone(self, phone: str):
        self.driver.find_element(*OrderFormLocators.phone_input).send_keys(phone)

    def click_next(self):
        self.driver.find_element(*OrderFormLocators.next_button).click()

    def fill_form(self, name, surname, address, metro_station, phone):
        """Заполняет всю форму за один вызов."""
        self.fill_name(name)
        self.fill_surname(surname)
        self.fill_address(address)
        self.select_metro_station(metro_station)
        self.fill_phone(phone)

    def get_name_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.name_error).text

    def get_surname_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.surname_error).text

    def get_address_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.address_error).text

    def get_phone_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.phone_error).text