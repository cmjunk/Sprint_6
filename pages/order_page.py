import re
import allure
from locators.order_page_locators import OrderForm as OrderFormLocators
from locators.order_page_locators import AboutRent as AboutRentLocators
from locators.order_page_locators import ConfirmOrder as ConfirmOrderLocators
from locators.order_page_locators import SuccessfullOrder as SuccessOrderLocators
from pages.base_page import BasePage


class OrderFormPage(BasePage):
    """Первый шаг формы заказа: Имя, Фамилия, Адрес, Станция метро, Телефон."""

    @allure.step("Заполнение имени: {name}")
    def fill_name(self, name: str):
        self.send_keys(OrderFormLocators.name_input, name)

    @allure.step("Заполнение фамилии: {surname}")
    def fill_surname(self, surname: str):
        self.send_keys(OrderFormLocators.surname_input, surname)

    @allure.step("Заполнение адреса: {address}")
    def fill_address(self, address: str):
        self.send_keys(OrderFormLocators.address_input, address)

    @allure.step("Выбор станции метро: {station_name}")
    def select_metro_station(self, station_name: str):
        self.click(OrderFormLocators.metro_station_dropdown)
        option_locator = OrderFormLocators.metro_station_option(station_name)
        self.wait_and_click(option_locator, timeout=10)

    @allure.step("Заполнение телефона: {phone}")
    def fill_phone(self, phone: str):
        self.send_keys(OrderFormLocators.phone_input, phone)

    @allure.step("Клик по кнопке 'Далее'")
    def click_next(self):
        self.click(OrderFormLocators.next_button)

    @allure.step("Заполнение формы заказа (шаг 1) целиком")
    def fill_form(self, name, surname, address, metro_station, phone):
        """Заполняет всю форму за один вызов."""
        self.fill_name(name)
        self.fill_surname(surname)
        self.fill_address(address)
        self.select_metro_station(metro_station)
        self.fill_phone(phone)

    @allure.step("Получение текста ошибки поля 'Имя'")
    def get_name_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.name_error).text

    @allure.step("Получение текста ошибки поля 'Фамилия'")
    def get_surname_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.surname_error).text

    @allure.step("Получение текста ошибки поля 'Адрес'")
    def get_address_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.address_error).text

    @allure.step("Получение текста ошибки поля 'Телефон'")
    def get_phone_error_text(self) -> str:
        return self.driver.find_element(*OrderFormLocators.phone_error).text


class AboutRentPage(BasePage):
    """Второй шаг формы заказа: дата, срок аренды, цвет, комментарий."""

    @allure.step("Выбор даты доставки: {day} {month_genitive} {year}")
    def select_delivery_date(self, day: str, month_genitive: str, year: str = "2026"):
        self.click(AboutRentLocators.delivery_date_input)
        date_locator = AboutRentLocators.get_date_locator(day, month_genitive, year)
        self.click(date_locator)

    @allure.step("Выбор срока аренды: {period_text}")
    def select_rental_period(self, period_text: str):
        self.click(AboutRentLocators.rental_period_dropdown)
        option_locator = AboutRentLocators.rental_period_option(period_text)
        self.click(option_locator)

    @allure.step("Выбор чёрного цвета самоката")
    def select_color_black(self):
        self.click(AboutRentLocators.scooter_color_black)

    @allure.step("Выбор серого цвета самоката")
    def select_color_grey(self):
        self.click(AboutRentLocators.scooter_color_grey)

    @allure.step("Заполнение комментария: {comment}")
    def fill_comment(self, comment: str):
        self.send_keys(AboutRentLocators.comment_input, comment)

    @allure.step("Клик по кнопке финального оформления заказа")
    def click_final_order_button(self):
        self.click(AboutRentLocators.final_order_button)

    @allure.step("Заполнение формы заказа (шаг 2) целиком")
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


class ConfirmOrderPage(BasePage):
    """Модальное окно 'Хотите оформить заказ?' (Да / Нет)."""

    @allure.step("Проверка отображения модального окна подтверждения заказа")
    def is_displayed(self, timeout: int = 5) -> bool:
        return self.is_visible(ConfirmOrderLocators.confirmation_order, timeout)

    @allure.step("Клик по кнопке 'Да' в модальном окне подтверждения")
    def click_yes(self):
        self.click(ConfirmOrderLocators.yes_button)

    @allure.step("Клик по кнопке 'Нет' в модальном окне подтверждения")
    def click_no(self):
        self.click(ConfirmOrderLocators.no_button)


class SuccessOrderPage(BasePage):
    """Экран 'Заказ оформлен' с номером заказа."""

    @allure.step("Проверка отображения экрана 'Заказ оформлен'")
    def is_displayed(self, timeout: int = 10) -> bool:
        try:
            self.wait_until(
                lambda d: "Заказ оформлен" in d.find_element(*SuccessOrderLocators.header).text,
                timeout=timeout,
            )
            return True
        except Exception:
            return False

    @allure.step("Получение номера заказа")
    def get_order_number(self) -> str:
        text = self.driver.find_element(*SuccessOrderLocators.order_number_text).text
        match = re.search(r"\d+", text)
        return match.group() if match else None

    @allure.step("Клик по кнопке 'Посмотреть статус'")
    def click_view_status(self):
        self.click(SuccessOrderLocators.view_status_button)