import datetime
import allure
from selenium.webdriver.support.ui import WebDriverWait
from main_page import MainPage
from order_form_page import OrderFormPage
from about_rent_page import AboutRentPage
from confirm_order_page import ConfirmOrderPage
from success_order_page import SuccessOrderPage
 
 
MONTHS_GENITIVE = {
    1: "января", 2: "февраля", 3: "марта", 4: "апреля",
    5: "мая", 6: "июня", 7: "июля", 8: "августа",
    9: "сентября", 10: "октября", 11: "ноября", 12: "декабря",
}
 
 
def get_future_date(days_ahead: int = 1):
    """Возвращает (день, месяц в родительном падеже) для даты 'сегодня + days_ahead'."""
    target = datetime.date.today() + datetime.timedelta(days=days_ahead)
    return str(target.day), MONTHS_GENITIVE[target.month]
 
 
@allure.title("Позитивный сценарий заказа через нижнюю кнопку 'Заказать' (набор данных 2)")
def test_order_via_bottom_button(driver):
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