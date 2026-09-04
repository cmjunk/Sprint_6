import allure
import pytest
from selenium import webdriver

from pages.main_page import MainPage
from pages.order_page import OrderFormPage, AboutRentPage, ConfirmOrderPage, SuccessOrderPage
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


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(5)

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Прикрепляет скриншот к Allure-отчёту, если тест упал."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )


def _place_order(driver, order_data):
    """Проходит флоу заказа до модалки подтверждения, возвращает объект этой страницы."""
    with allure.step(f"Открыть главную страницу и нажать кнопку 'Заказать' ({order_data['order_button']})"):
        driver.get(BASE_URL)
        main_page = MainPage(driver)
        main_page.accept_cookies()
        if order_data["order_button"] == "top":
            main_page.click_top_order_button()
        else:
            main_page.click_bottom_order_button()

    with allure.step("Заполнить форму персональных данных"):
        order_form = OrderFormPage(driver)
        order_form.fill_form(
            name=order_data["name"],
            surname=order_data["surname"],
            address=order_data["address"],
            metro_station=order_data["metro_station"],
            phone=order_data["phone"],
        )
        order_form.click_next()

    with allure.step("Заполнить данные об аренде"):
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


@pytest.fixture(params=list(ORDER_DATASETS.values()), ids=list(ORDER_DATASETS.keys()))
def order_data(request):
    return request.param


@pytest.fixture
def confirm_page(driver, order_data):
    return _place_order(driver, order_data)


@pytest.fixture
def success_page(driver, confirm_page):
    with allure.step("Подтвердить заказ"):
        confirm_page.click_yes()
    return SuccessOrderPage(driver)


@pytest.fixture
def success_page_top(driver):
    """Готовый экран успеха для сценария заказа через верхнюю кнопку."""
    confirm_page = _place_order(driver, ORDER_DATASETS["top_button"])
    with allure.step("Подтвердить заказ"):
        confirm_page.click_yes()
    return SuccessOrderPage(driver)


@pytest.fixture
def success_page_bottom(driver):
    """Готовый экран успеха для сценария заказа через нижнюю кнопку."""
    confirm_page = _place_order(driver, ORDER_DATASETS["bottom_button"])
    with allure.step("Подтвердить заказ"):
        confirm_page.click_yes()
    return SuccessOrderPage(driver)