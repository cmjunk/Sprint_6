import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException


class BasePage:
    """Родительский класс"""

    def __init__(self, driver):
        self.driver = driver


    @allure.step("Клик по элементу {locator}")
    def click(self, locator, timeout: int = 10):
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввод текста '{text}' в элемента {locator}")
    def send_keys(self, locator, text: str):
        self.driver.find_element(*locator).send_keys(text)

    @allure.step("Проверка наличия элемента {locator} в DOM")
    def is_element_present(self, locator) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    @allure.step("Ожидание видимости элемента {locator}")
    def wait_for_visibility(self, locator, timeout: int = 10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Проверка видимости элемента {locator}")
    def is_visible(self, locator, timeout: int = 5) -> bool:
        """Аналог is_displayed(): True, если элемент появился за timeout секунд."""
        try:
            self.wait_for_visibility(locator, timeout)
            return True
        except Exception:
            return False

    @allure.step("Получение текста элемента {locator}")
    def get_text(self, locator, timeout: int = 10) -> str:
        """Дожидается видимости элемента и возвращает его текст."""
        return self.wait_for_visibility(locator, timeout).text

    @allure.step("Ожидание кликабельности и клик по элементу {locator}")
    def wait_and_click(self, locator, timeout: int = 10):
        """Дожидается, пока элемент станет кликабельным, и кликает по нему."""
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step("Ожидание произвольного условия")
    def wait_until(self, condition, timeout: int = 10):
        """Дожидается произвольного условия."""
        return WebDriverWait(self.driver, timeout).until(condition)

    @allure.step("Переключение на последнюю открытую вкладку")
    def switch_to_new_window(self):
        """Переключиться на последнюю открытую вкладку браузера."""
        self.driver.switch_to.window(self.driver.window_handles[-1])