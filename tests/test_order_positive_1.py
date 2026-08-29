import datetime
import allure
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
 
 
@allure.title("Позитивный сценарий заказа через верхнюю кнопку 'Заказать' (набор данных 1)")
def test_order_via_top_button(driver):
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