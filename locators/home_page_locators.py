from selenium.webdriver.common.by import By

class MainPage:
    order_top_button = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")# Верхняя кнопка "Заказать"
    order_bottom_button = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']") # Нижняя кнопка "Заказать"
    order_status_button = (By.XPATH, "//button[text()='Статус заказа']") # Статус заказа
    yandex_logo = (By.CSS_SELECTOR, "a[class*='Header_LogoYandex']") # Логотип Яндекс
    scooter_logo = (By.CSS_SELECTOR, "a[class*='Header_LogoScooter']") # Логотип Самокат
    cookie_accept_button = (By.CSS_SELECTOR, "div.App_CookieConsent__1yUIN button") # Cookies
    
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
