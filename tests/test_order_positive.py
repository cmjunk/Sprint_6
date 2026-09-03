import allure
import pytest

from selenium.webdriver.support.ui import WebDriverWait

from pages.main_page import MainPage
from pages.order_page import OrderFormPage
from pages.order_page import AboutRentPage
from pages.order_page import ConfirmOrderPage
from pages.order_page import SuccessOrderPage
from helpers.date_helpers import get_future_date

BASE_URL = "https://qa-scooter.praktikum-services.ru"

ORDER_DATASETS = {
    "top_button": dict(
        order_button="top",
        name="Анна",
        surname="Иванова",
        address="ул. Садовая, д. 13",
        metro_station="Красные Ворота",
        phone="+79001234567",
        period_text="сутки",
        color="black",
        comment="Позвоните за 10 минут",
    ),
    "bottom_button": dict(
        order_button="bottom",
        name="Игорь",
        surname="Петров",
        address="Ленинский проспект, д. 15",
        metro_station="Университет",
        phone="+79997654321",
        period_text="трое суток",
        color="grey",
        comment="",
    ),
}


@allure.epic("Самокат")
@allure.feature("Заказ самоката")
class TestOrderPositive:

    @pytest.fixture(params=list(ORDER_DATASETS.values()), ids=list(ORDER_DATASETS.keys()))
    def order_data(self, request):
        return request.param

    @pytest.fixture
    def confirm_page(self, driver, order_data):
        """Доводит заказ до модалки подтверждения, возвращает объект этой страницы."""
        driver.get(BASE_URL)

        main_page = MainPage(driver)
        main_page.accept_cookies()
        if order_data["order_button"] == "top":
            main_page.click_top_order_button()
        else:
            main_page.click_bottom_order_button()

        order_form = OrderFormPage(driver)
        order_form.fill_form(
            name=order_data["name"],
            surname=order_data["surname"],
            address=order_data["address"],
            metro_station=order_data["metro_station"],
            phone=order_data["phone"],
        )
        order_form.click_next()

        day, month_genitive = get_future_date(days_ahead=1)
        about_rent = AboutRentPage(driver)
        about_rent.fill_rental_info(
            day=day,
            month_genitive=month_genitive,
            period_text=order_data["period_text"],
            color=order_data["color"],
            comment=order_data["comment"],
        )
        about_rent.click_final_order_button()

        return ConfirmOrderPage(driver)

    @pytest.fixture
    def success_page(self, driver, confirm_page):
        """Подтверждает заказ, возвращает объект страницы успеха."""
        confirm_page.click_yes()
        return SuccessOrderPage(driver)

    @allure.title("Модальное окно подтверждения заказа отображается")
    def test_confirm_dialog_is_displayed(self, confirm_page):
        assert confirm_page.is_displayed() is True

    @allure.title("Экран 'Заказ оформлен' отображается после подтверждения")
    def test_success_screen_is_displayed(self, success_page):
        assert success_page.is_displayed() is True

    @allure.title("Переход по логотипу после оформления заказа ведёт на нужную страницу")
    def test_logo_click_after_order(self, driver, order_data, success_page):
        main_page = MainPage(driver)
        success_page.click_view_status()

        if order_data["order_button"] == "top":
            main_page.click_scooter_logo()
            assert driver.current_url == f"{BASE_URL}/"
        else:
            main_page.click_yandex_logo()
            main_page.switch_to_new_window()
            WebDriverWait(driver, 10).until(
                lambda d: "zen" in d.current_url or "dzen" in d.current_url
            )
            assert "zen" in driver.current_url or "dzen" in driver.current_url