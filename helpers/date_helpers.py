import datetime

from data.months import MONTHS_GENITIVE


def get_future_date(days_ahead: int = 1):
    """Возвращает (день, месяц в родительном падеже) для даты 'сегодня + days_ahead'."""
    target = datetime.date.today() + datetime.timedelta(days=days_ahead)
    return str(target.day), MONTHS_GENITIVE[target.month]