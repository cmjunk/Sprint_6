import allure
from locators.home_page_locators import MainPage as MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    """Методы для работы с главной страницей (шапка, футер, блок FAQ)."""

    @allure.step("Закрытие баннера cookies, если он есть на странице")
    def accept_cookies(self):
        if self.is_element_present(MainPageLocators.cookie_accept_button):
            self.click(MainPageLocators.cookie_accept_button)

    @allure.step("Клик по верхней кнопке 'Заказать'")
    def click_top_order_button(self):
        self.click(MainPageLocators.order_top_button)

    @allure.step("Клик по нижней кнопке 'Заказать'")
    def click_bottom_order_button(self):
        self.click(MainPageLocators.order_bottom_button)

    @allure.step("Клик по кнопке 'Статус заказа'")
    def click_status_order_button(self):
        self.click(MainPageLocators.order_status_button)

    @allure.step("Клик по логотипу самоката")
    def click_scooter_logo(self):
        self.click(MainPageLocators.scooter_logo)

    @allure.step("Клик по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click(MainPageLocators.yandex_logo)

    @allure.step("Проверка перехода на страницу Дзена")
    def is_zen_page_opened(self, timeout: int = 10) -> bool:
        """Дожидается, пока URL текущей вкладки не станет указывать на Дзен."""
        try:
            self.wait_until(
                lambda d: "zen" in d.current_url or "dzen" in d.current_url,
                timeout,
            )
            return True
        except Exception:
            return False

    @allure.step("Клик по вопросу в FAQ")
    def click_question(self, question_locator):
        """question_locator берётся из locators.QuestionsList в тесте."""
        self.click(question_locator)

    @allure.step("Проверка, что ответ на вопрос раскрыт")
    def is_answer_expanded(self, question_locator) -> bool:
        return self.driver.find_element(*question_locator).get_attribute("aria-expanded") == "true"

    @allure.step("Получение текста ответа на вопрос FAQ")
    def get_answer_text(self, answer_locator, timeout: int = 20) -> str:
        """Дожидается появления ответа и возвращает его текст.

        answer_locator берётся из locators.AnswersList в тесте.
        """
        return self.get_text(answer_locator, timeout)