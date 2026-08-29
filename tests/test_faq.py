import allure
 
from main_page import MainPage
from locators import QuestionsList, AnswersList
 
 
BASE_URL = "https://qa-scooter.praktikum-services.ru"
 
 
@allure.epic("Самокат")
@allure.feature("FAQ")
class TestFaq:
 
    @allure.title("Раскрытие вопроса 'Сколько это стоит? И как оплатить?'")
    def test_faq_price_payment(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.price_payment)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.price_payment) is True
            answer = page.get_answer_text(AnswersList.price_payment_answer)
            assert answer != "'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'"
 
    @allure.title("Раскрытие вопроса 'Хочу сразу несколько самокатов! Так можно?'")
    def test_faq_several_scooters(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.several_scooters)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.several_scooters) is True
            answer = page.get_answer_text(AnswersList.several_scooters_answer)
            assert answer != "'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'"
 
    @allure.title("Раскрытие вопроса 'Как рассчитывается время аренды?'")
    def test_faq_rent_estimation(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.rent_estimation)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.rent_estimation) is True
            answer = page.get_answer_text(AnswersList.rent_estimation_answer)
            assert answer != "'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'"
 
    @allure.title("Раскрытие вопроса 'Можно ли заказать самокат прямо на сегодня?'")
    def test_faq_order_today(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.order_today)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.order_today) is True
            answer = page.get_answer_text(AnswersList.order_today_answer)
            assert answer != "'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'"
 
    @allure.title("Раскрытие вопроса 'Можно ли продлить заказ или вернуть самокат раньше?'")
    def test_faq_order_extension(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.order_extension)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.order_extension) is True
            answer = page.get_answer_text(AnswersList.order_extension_answer)
            assert answer != "'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'"
 
    @allure.title("Раскрытие вопроса 'Вы привозите зарядку вместе c самокатом?'")
    def test_faq_charger_included(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.charger_included)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.charger_included) is True
            answer = page.get_answer_text(AnswersList.charger_included_answer)
            assert answer != "'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'"
 
    @allure.title("Раскрытие вопроса 'Можно ли отменить заказ?'")
    def test_faq_order_cancellation(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.order_cancellation)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.order_cancellation) is True
            answer = page.get_answer_text(AnswersList.order_cancellation_answer)
            assert answer != "'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'"
 
    @allure.title("Раскрытие вопроса 'Я живу за МКАДом, привезёте?'")
    def test_faq_scooter_delivery(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()
 
        with allure.step("Кликнуть на вопрос"):
            page.click_question(QuestionsList.scooter_delivery)
 
        with allure.step("Проверить, что ответ раскрылся и содержит текст"):
            assert page.is_answer_expanded(QuestionsList.scooter_delivery) is True
            answer = page.get_answer_text(AnswersList.scooter_delivery_answer)
            assert answer != "'Да, обязательно. Всем самокатов! И Москве, и Московской области.'"