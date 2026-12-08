cities = {
    'Helsink': {
        "population": "694,4 K",
        "country": "Finland", 
        "fact": "основан в 12 июня 1550 году"
    },
    "Moskow": {
        "population": "13,3 M ",
        "country": "Russia", 
        "fact": " Город не входит в состав Московской области"
    },
    "hulaipole": {
        "population": "300-500 осталось людей ((( ",
        "country": "Ukraina", 
        "fact": "тут родился Нестор Махно"
    }
}
for city, info in cities.items():
    print(f"\nГород: {city}")
    print(f"Страна: {info['country']}")
    print(f"Население: {info['population']}")
    print(f"Факт: {info['fact']}")