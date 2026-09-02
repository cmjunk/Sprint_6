import allure

from selenium.webdriver.support.ui import WebDriverWait

from pages.main_page import MainPage
from pages.order_page import OrderFormPage
from pages.order_page import AboutRentPage
from pages.order_page import ConfirmOrderPage
from pages.order_page import SuccessOrderPage
from date_helpers import get_future_date


@allure.epic("Самокат")
@allure.feature("Заказ самоката")
class TestOrderPositive:

    @allure.title("Позитивный сценарий заказа через верхнюю кнопку 'Заказать' (набор данных 1)")
    def test_order_via_top_button(self, driver):
        driver.get("https://qa-scooter.praktikum-services.ru")

        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_top_order_button()

        order_form = OrderFormPage(driver)
        order_form.fill_form(
            name="Анна",
            surname="Иванова",
            address="ул. Садовая, д. 13",
            metro_station="Красные Ворота",
            phone="+79001234567"
        )
        order_form.click_next()

        day, month_genitive = get_future_date(days_ahead=1)

        about_rent = AboutRentPage(driver)
        about_rent.fill_rental_info(
            day=day,
            month_genitive=month_genitive,
            period_text="сутки",
            color="black",
            comment="Позвоните за 10 минут"
        )
        about_rent.click_final_order_button()

        confirm = ConfirmOrderPage(driver)
        assert confirm.is_displayed()
        confirm.click_yes()

        success = SuccessOrderPage(driver)
        assert success.is_displayed()

        with allure.step("Проверить переход на главную страницу по клику на логотип 'Самоката'"):
            success.click_view_status()
            main_page.click_scooter_logo()
            assert driver.current_url == "https://qa-scooter.praktikum-services.ru/"

    @allure.title("Позитивный сценарий заказа через нижнюю кнопку 'Заказать' (набор данных 2)")
    def test_order_via_bottom_button(self, driver):
        driver.get("https://qa-scooter.praktikum-services.ru")

        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_bottom_order_button()

        order_form = OrderFormPage(driver)
        order_form.fill_form(
            name="Игорь",
            surname="Петров",
            address="Ленинский проспект, д. 15",
            metro_station="Университет",
            phone="+79997654321"
        )
        order_form.click_next()

        day, month_genitive = get_future_date(days_ahead=1)

        about_rent = AboutRentPage(driver)
        about_rent.fill_rental_info(
            day=day,
            month_genitive=month_genitive,
            period_text="трое суток",
            color="grey",
            comment=""
        )
        about_rent.click_final_order_button()

        confirm = ConfirmOrderPage(driver)
        assert confirm.is_displayed()
        confirm.click_yes()

        success = SuccessOrderPage(driver)
        assert success.is_displayed()

        with allure.step("Проверить переход на страницу Дзена по клику на логотип Яндекса"):
            success.click_view_status()
            main_page.click_yandex_logo()
            main_page.switch_to_new_window()
            WebDriverWait(driver, 10).until(
                lambda d: "zen" in d.current_url or "dzen" in d.current_url
            )
            assert "zen" in driver.current_url or "dzen" in driver.current_url