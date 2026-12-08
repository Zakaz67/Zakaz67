cities = {
    "Helsinki": {
        "country": "Finland",
        "population": "694,4 K",
        "fact": "Основан в 1550 году",
        "valute": "евро",
        "language": "финский",
    },
    "Moscow": {
        "country": "Russia",
        "population": "13,3 M",
        "fact": "Столица России",
        "valute": "рубль",
        "language": "рус",
    },
    "Astana": {
        "country": "Kazakhstan",
        "population": "1,5 M",
        "fact": "Столица Казахстана",
        "valute": "тенге",
        "language": "кз",
    },
    "hulaipole": {
        "population": "300-500 осталось людей ((( ",
        "country": "Ukraina", 
        "fact": "тут родился Нестор Махно",
        "valute": "гривны",
        "language": "укр",
    }
}

for city, info in cities.items():
    print(f"\nГород: {city}")
    print(f"Страна: {info['country']}")
    print(f"Население: {info['population']}")
    print(f"Факт: {info['fact']}")
    print(f"валюта: {info['valute']}")
    print(f"язык: {info['language']}")
