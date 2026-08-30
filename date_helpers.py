import datetime
 
 
MONTHS_GENITIVE = {
    1: "января", 2: "февраля", 3: "марта", 4: "апреля",
    5: "мая", 6: "июня", 7: "июля", 8: "августа",
    9: "сентября", 10: "октября", 11: "ноября", 12: "декабря",
}
 
 
def get_future_date(days_ahead: int = 1):
    """Возвращает (день, месяц в родительном падеже) для даты 'сегодня + days_ahead'."""
    target = datetime.date.today() + datetime.timedelta(days=days_ahead)
    return str(target.day), MONTHS_GENITIVE[target.month]
 