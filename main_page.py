from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPage as MainPageLocators, QuestionsList, AnswersList
from selenium.common.exceptions import NoSuchElementException


class MainPage:
    def __init__(self, driver):
        self.driver = driver

    def accept_cookies(self):
        """Закрывает баннер согласия на cookies, если он есть на странице."""
        try:
            self.driver.find_element(*MainPageLocators.cookie_accept_button).click()
        except NoSuchElementException:
            pass

    def click_top_order_button(self):
        self.driver.find_element(*MainPageLocators.order_top_button).click()

    def click_bottom_order_button(self):
        self.driver.find_element(*MainPageLocators.order_bottom_button).click()

    def click_status_order_button(self):
        self.driver.find_element(*MainPageLocators.order_status_button).click()

    def click_scooter_logo(self):
        self.driver.find_element(*MainPageLocators.scooter_logo).click()

    def click_yandex_logo(self):
        self.driver.find_element(*MainPageLocators.yandex_logo).click()

    def switch_to_new_window(self):
        """Переключиться на последнюю открытую вкладку (после клика по логотипу Яндекса)."""
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def click_question(self, question_locator):
        self.driver.find_element(*question_locator).click()

    def is_answer_expanded(self, question_locator) -> bool:
        button = self.driver.find_element(*question_locator)
        return button.get_attribute("aria-expanded") == "true"

    def get_answer_text(self, answer_locator, timeout: int = 20) -> str:
        """Дожидается появления ответа и возвращает его текст."""
        answer_element = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(answer_locator)
        )
        return answer_element.text