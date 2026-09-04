import allure

from pages.main_page import MainPage
from conftest import BASE_URL


@allure.epic("Самокат")
@allure.feature("Заказ самоката")
class TestOrderPositive:

    @allure.title("Модальное окно подтверждения заказа отображается")
    def test_confirm_dialog_is_displayed(self, confirm_page):
        with allure.step("Проверить, что модальное окно подтверждения отображается"):
            assert confirm_page.is_displayed() is True

    @allure.title("Экран 'Заказ оформлен' отображается после подтверждения")
    def test_success_screen_is_displayed(self, success_page):
        with allure.step("Проверить, что экран 'Заказ оформлен' отображается"):
            assert success_page.is_displayed() is True

    @allure.title("Клик по логотипу 'Самоката' после заказа через верхнюю кнопку ведёт на главную")
    def test_logo_click_after_top_order(self, driver, success_page_top):
        with allure.step("Кликнуть по логотипу 'Самоката' и проверить переход на главную страницу"):
            main_page = MainPage(driver)
            success_page_top.click_view_status()
            main_page.click_scooter_logo()
            assert driver.current_url == f"{BASE_URL}/"

    @allure.title("Клик по логотипу Яндекса после заказа через нижнюю кнопку ведёт на страницу Дзена")
    def test_logo_click_after_bottom_order(self, driver, success_page_bottom):
        with allure.step("Кликнуть по логотипу Яндекса и проверить переход на страницу Дзена"):
            main_page = MainPage(driver)
            success_page_bottom.click_view_status()
            main_page.click_yandex_logo()
            main_page.switch_to_new_window()
            assert main_page.is_zen_page_opened()