import allure
import pytest

from pages.main_page import MainPage
from locators.home_page_locators import QuestionsList, AnswersList


BASE_URL = "https://qa-scooter.praktikum-services.ru"


@allure.epic("Самокат")
@allure.feature("FAQ")
class TestFaq:

    @allure.title("Раскрытие вопроса '{title}'")
    @pytest.mark.parametrize(
        "title, question_locator, answer_locator, expected_answer_text",
        [
            (
                "Сколько это стоит? И как оплатить?",
                QuestionsList.price_payment,
                AnswersList.price_payment_answer,
                "Сутки — 400 рублей. Оплата курьеру — наличными или картой.",
            ),
            (
                "Хочу сразу несколько самокатов! Так можно?",
                QuestionsList.several_scooters,
                AnswersList.several_scooters_answer,
                "Пока что у нас так: один заказ — один самокат. Если хотите покататься "
                "с друзьями, можете просто сделать несколько заказов — один за другим.",
            ),
            (
                "Как рассчитывается время аренды?",
                QuestionsList.rent_estimation,
                AnswersList.rent_estimation_answer,
                "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение "
                "дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ "
                "курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится "
                "9 мая в 20:30.",
            ),
            (
                "Можно ли заказать самокат прямо на сегодня?",
                QuestionsList.order_today,
                AnswersList.order_today_answer,
                "Только начиная с завтрашнего дня. Но скоро станем расторопнее.",
            ),
            (
                "Можно ли продлить заказ или вернуть самокат раньше?",
                QuestionsList.order_extension,
                AnswersList.order_extension_answer,
                "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку "
                "по красивому номеру 1010.",
            ),
            (
                "Вы привозите зарядку вместе c самокатом?",
                QuestionsList.charger_included,
                AnswersList.charger_included_answer,
                "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — "
                "даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
            ),
            (
                "Можно ли отменить заказ?",
                QuestionsList.order_cancellation,
                AnswersList.order_cancellation_answer,
                "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки "
                "тоже не попросим. Все же свои.",
            ),
            (
                "Я живу за МКАДом, привезёте?",
                QuestionsList.scooter_delivery,
                AnswersList.scooter_delivery_answer,
                "Да, обязательно. Всем самокатов! И Москве, и Московской области.",
            ),
        ],
        ids=[
            "price_payment",
            "several_scooters",
            "rent_estimation",
            "order_today",
            "order_extension",
            "charger_included",
            "order_cancellation",
            "scooter_delivery",
        ],
    )
    def test_faq_answer_expanded(
        self, driver, title, question_locator, answer_locator, expected_answer_text
    ):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.accept_cookies()

        with allure.step("Кликнуть на вопрос"):
            page.click_question(question_locator)

        with allure.step("Проверить, что ответ раскрылся и содержит ожидаемый текст"):
            assert page.is_answer_expanded(question_locator) is True
            answer = page.get_answer_text(answer_locator)
            assert answer == expected_answer_text