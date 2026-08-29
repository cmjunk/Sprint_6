from selenium.webdriver.common.by import By

class QuestionsList:
    price_payment = [By.ID, 'accordion__heading-0'] # Сколько это стоит? И как оплатить?
    several_scooters = [By.ID, 'accordion__heading-1'] # Хочу сразу несколько самокатов! Так можно?
    rent_estimation = [By.ID, 'accordion__heading-2'] # Как рассчитывается время аренды?
    order_today = [By.ID, 'accordion__heading-3'] # Можно ли заказать самокат прямо на сегодня?
    order_extension = [By.ID, 'accordion__heading-4'] # Можно ли заказать самокат прямо на сегодня?
    charger_included = [By.ID, 'accordion__heading-5'] # Вы привозите зарядку вместе с самокатом?
    order_cancellation = [By.ID, 'accordion__heading-6'] # Можно ли отменить заказ?
    scooter_delivery = [By.ID, 'accordion__heading-7'] # Я живу за МКАДом, привезете?

class AnswersList:
    price_payment_answer = (By.XPATH, "//div[@id='accordion__heading-0']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")
    several_scooters_answer = (By.XPATH, "//div[@id='accordion__heading-1']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")
    rent_estimation_answer = (By.XPATH, "//div[@id='accordion__heading-2']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")
    order_today_answer = (By.XPATH, "//div[@id='accordion__heading-3']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")
    order_extension_answer = (By.XPATH, "//div[@id='accordion__heading-4']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")
    charger_included_answer = (By.XPATH, "//div[@id='accordion__heading-5']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")
    order_cancellation_answer = (By.XPATH, "//div[@id='accordion__heading-6']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")
    scooter_delivery_answer = (By.XPATH, "//div[@id='accordion__heading-7']" "/ancestor::div[@class='accordion__item']""//div[contains(@class, 'accordion__panel')]")

class MainPage:
    order_top_button = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")# Верхняя кнопка "Заказать"
    order_bottom_button = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']") # Нижняя кнопка "Заказать"
    order_status_button = (By.XPATH, "//button[text()='Статус заказа']") # Статус заказа
    yandex_logo = (By.CSS_SELECTOR, "a[class*='Header_LogoYandex']") # Логотип Яндекс
    scooter_logo = (By.CSS_SELECTOR, "a[class*='Header_LogoScooter']") # Логотип Самокат
    cookie_accept_button = (By.CSS_SELECTOR, "div.App_CookieConsent__1yUIN button") # Cookies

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