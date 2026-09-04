from selenium.webdriver.common.by import By

class OrderForm:
    name_input = (By.CSS_SELECTOR, "input[placeholder='* Имя']")# Имя
    name_error = (By.XPATH, "//input[@placeholder='* Имя']/following-sibling::div[contains(@class, 'Input_ErrorMessage')]") # Введите корректное имя
    surname_input = (By.CSS_SELECTOR, "input[placeholder='* Фамилия']") # Фамилия
    surname_error = (By.XPATH, "//input[@placeholder='* Фамилия']/following-sibling::div[contains(@class, 'Input_ErrorMessage')]") # Введите корректную фамилию
    address_input = (By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']") # Адрес
    address_error = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']/following-sibling::div[contains(@class, 'Input_ErrorMessage')]") # Введите корректный адрес
    metro_station_dropdown = (By.CSS_SELECTOR, "input[placeholder='* Станция метро']") # Станция метро (список)
    @staticmethod
    def metro_station_option(station_name: str):
        return (By.XPATH, f"//div[contains(@class, 'Order_Text')][text()='{station_name}']")

    phone_input = (By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']") # Телефон
    phone_error = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']/following-sibling::div[contains(@class, 'Input_ErrorMessage')]") # Введите корректный номер
    next_button = (By.XPATH, "//div[contains(@class, 'Order_NextButton')]//button[text()='Далее']") # Кнопка Далее

class AboutRent:
    delivery_date_input = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']") # Когда привезти самокат (календарь)
    @staticmethod
    def get_date_locator(day: str, month_genitive: str, year: str = "2026"):
        return (By.XPATH, f"//div[contains(@class, 'react-datepicker__day') and not(contains(@class, 'outside-month'))]" f"[contains(@aria-label, '{day}-е {month_genitive} {year} г.')]")

    rental_period_dropdown = (By.CSS_SELECTOR, "div.Dropdown-control") # Срок аренды (список)
    @staticmethod
    def rental_period_option(period_text: str):
        return (By.XPATH, f"//div[@class='Dropdown-option' and text()='{period_text}']")

    scooter_color_black = (By.CSS_SELECTOR, "label[for='black']") # Черный жемчуг
    scooter_color_grey = (By.CSS_SELECTOR, "label[for='grey']") # Серая безысходность
    comment_input = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
    final_order_button = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")

class ConfirmOrder:
    confirmation_order = (By.CSS_SELECTOR, "div.Order_ModalHeader__3FDaJ") # Хотите оформить заказ?
    no_button = (By.XPATH, "//div[contains(@class, 'Order_Modal')]//button[text()='Нет']") # Нет
    yes_button = (By.XPATH, "//div[contains(@class, 'Order_Modal')]//button[text()='Да']") # Да

class SuccessfullOrder:
    header = (By.CSS_SELECTOR, "div.Order_ModalHeader__3FDaJ") # Заказ оформлен
    order_number_text = (By.CSS_SELECTOR, "div.Order_Text__2broi") # Номер заказа
    view_status_button = (By.XPATH, "//div[contains(@class, 'Order_NextButton')]//button[text()='Посмотреть статус']") # Посмотреть статус