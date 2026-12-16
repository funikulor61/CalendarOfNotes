import holidays

# Получаем праздники Беларуси за нужные годы (используем русский язык для названий)
by_holidays = holidays.BY(years=range(1980, 2061), language="ru")

# Создаем словарь: {"ДД.ММ.ГГГГ": "Название праздника"}
dates_dict = {
    d.strftime("%d.%m.%Y"): name 
    for d, name in sorted(by_holidays.items())
}

print(dates_dict)