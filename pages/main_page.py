from locators.home_page_locators import MainPage as MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    """Методы для работы с главной страницей (шапка, футер, блок FAQ)."""

    def accept_cookies(self):
        """Закрывает баннер согласия на cookies, если он есть на странице."""
        if self.is_element_present(MainPageLocators.cookie_accept_button):
            self.click(MainPageLocators.cookie_accept_button)

    def click_top_order_button(self):
        self.click(MainPageLocators.order_top_button)

    def click_bottom_order_button(self):
        self.click(MainPageLocators.order_bottom_button)

    def click_status_order_button(self):
        self.click(MainPageLocators.order_status_button)

    def click_scooter_logo(self):
        self.click(MainPageLocators.scooter_logo)

    def click_yandex_logo(self):
        self.click(MainPageLocators.yandex_logo)

    def click_question(self, question_locator):
        """question_locator берётся из locators.QuestionsList в тесте."""
        self.click(question_locator)

    def is_answer_expanded(self, question_locator) -> bool:
        return self.driver.find_element(*question_locator).get_attribute("aria-expanded") == "true"

    def get_answer_text(self, answer_locator, timeout: int = 20) -> str:
        """Дожидается появления ответа и возвращает его текст.

        answer_locator берётся из locators.AnswersList в тесте.
        """
        return self.get_text(answer_locator, timeout)