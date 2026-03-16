import phonenumbers
from phonenumbers import geocoder, carrier, timezone, number_type
import requests
import socket

def phone_info():
    num = input("Введите номер (+...): ")

    try:
        parsed = phonenumbers.parse(num)

        zones = timezone.time_zones_for_number(parsed)

        t = number_type(parsed)
        if t == phonenumbers.PhoneNumberType.MOBILE:
            t = "Мобильный"
        elif t == phonenumbers.PhoneNumberType.FIXED_LINE:
            t = "Стационарный"
        else:
            t = "Неизвестно"

        print("\n========== ИНФО НОМЕРА ==========")
        print("Регион:", geocoder.description_for_number(parsed, "ru"))
        print("Оператор:", carrier.name_for_number(parsed, "ru"))
        print("Тип номера:", t)
        print("Часовой пояс:", zones[0])
        print("Валидный:", phonenumbers.is_valid_number(parsed))
        print("================================")

    except:
        print("Ошибка номера")

    input("\nНажми Enter...")


def phone_check():
    num = input("Введите номер: ")

    try:
        parsed = phonenumbers.parse(num)

        print("\n========== ПРОВЕРКА ==========")
        print("Существует:", phonenumbers.is_valid_number(parsed))
        print("Возможный:", phonenumbers.is_possible_number(parsed))
        print("================================")

    except:
        print("Ошибка номера")

    input("\nНажми Enter...")


def ip_info():
    ip = input("Введите IP: ")

    try:
        r = requests.get("http://ip-api.com/json/" + ip)
        data = r.json()

        print("\n========== ИНФО IP ==========")
        print("Страна:", data.get("country"))
        print("Регион:", data.get("regionName"))
        print("Город:", data.get("city"))
        print("Провайдер:", data.get("isp"))
        print("Часовой пояс:", data.get("timezone"))
        print("================================")

    except:
        print("Ошибка IP")

    input("\nНажми Enter...")


def email_info():
    email = input("Введите email: ")

    try:
        domain = email.split("@")[1]

        print("\n========== ИНФО EMAIL ==========")
        print("Email:", email)
        print("Домен:", domain)

        if "gmail.com" in domain:
            print("Тип: Google почта")
        elif "yandex" in domain:
            print("Тип: Яндекс почта")
        elif "mail.ru" in domain:
            print("Тип: Mail.ru почта")
        else:
            print("Тип: неизвестно")

        print("================================")

    except:
        print("Ошибка email")

    input("\nНажми Enter...")


def site_info():
    site = input("Введите сайт (example.com): ")

    try:
        ip = socket.gethostbyname(site)

        print("\n========== ИНФО САЙТА ==========")
        print("Домен:", site)
        print("IP сайта:", ip)
        print("================================")

    except:
        print("Ошибка сайта")

    input("\nНажми Enter...")


while True:

    print("""
================================
        ANGEL KOROL TOOL
================================
1 - Инфо по номеру
2 - Проверка номера
3 - Инфо по IP
4 - Инфо по email
5 - Инфо по сайту
6 - Выход
================================
""")

    choice = input("Выбери: ")

    if choice == "1":
        phone_info()

    elif choice == "2":
        phone_check()

    elif choice == "3":
        ip_info()

    elif choice == "4":
        email_info()

    elif choice == "5":
        site_info()

    elif choice == "6":
        break
