

import math
from datetime import date


today = date.today()
formatted_date = today.strftime("%d.%m.%Y")
ACTUAL_DATE = formatted_date


# ============================================================================
#
# ----------------------------------------------------------------------------
# kind: 'nedvizh' (недвижимость), 'travel' (путешествие),
#       'transport' (транспорт), 'med' (медицина)
#
# Модели расчёта:
#   nedvizh:   цена = max(min_price, rate * sum * days/365)
#   travel:    цена = max(min_price, rate_per_day * days * sum_coef)
#   transport: цена = max(min_price, rate * sum * days/365)
#   med:       цена = max(min_price, rate_per_month * ceil(days/30))
# ============================================================================

PRODUCTS = [
    # ------------------------------ НЕДВИЖИМОСТЬ ------------------------------
    {
        "kind": "nedvizh",
        "company": "ВСК",
        "product": "Страхование квартиры",
        "rate": 0.0009,          # 0,09% от страховой суммы в год
        "min_price": 943,        # реальный минимум с сайта vsk.ru
        "features": "пожар, взрыв, залив, стихия; франшиза 0 ₽",
        "rating": "ruAA+",
    },
    {
        "kind": "nedvizh",
        "company": "СберСтрахование",
        "product": "Защита дома",
        "rate": 0.0010,
        "min_price": 990,
        "features": "конструктив + отделка; оформление онлайн за 5 минут",
        "rating": "ruAAA",
    },
    {
        "kind": "nedvizh",
        "company": "Ингосстрах",
        "product": "Мой дом",
        "rate": 0.0011,
        "min_price": 1500,
        "features": "конструктив, отделка, имущество; помощь на дому",
        "rating": "ruAA+",
    },
    {
        "kind": "nedvizh",
        "company": "АльфаСтрахование",
        "product": "Квартира+",
        "rate": 0.0013,
        "min_price": 1200,
        "features": "всё выше + гражданская ответственность перед соседями",
        "rating": "ruAAA",
    },

    # ------------------------------ ПУТЕШЕСТВИЕ ------------------------------
    {
        "kind": "travel",
        "company": "Совкомбанк Страхование",
        "product": "ВЗР Базовый",
        "rate_per_day": 35,
        "min_price": 400,
        "sum_coef": {30_000: 1.0, 50_000: 1.25, 100_000: 1.7},
        "features": "медицина, транспортировка, отмена поездки",
        "rating": "A+",
    },
    {
        "kind": "travel",
        "company": "Т-Страхование",
        "product": "ВЗР Оптимум",
        "rate_per_day": 55,
        "min_price": 500,
        "sum_coef": {30_000: 1.0, 50_000: 1.2, 100_000: 1.6},
        "features": "+ COVID-19, связь с врачом 24/7, урегулирование в WhatsApp",
        "rating": "A+",
    },
    {
        "kind": "travel",
        "company": "АльфаСтрахование",
        "product": "ВЗР За границу",
        "rate_per_day": 58,
        "min_price": 550,
        "sum_coef": {30_000: 1.0, 50_000: 1.2, 100_000: 1.65},
        "features": "в базе признаётся заражение COVID-19, активный отдых",
        "rating": "ruAAA",
    },
    {
        "kind": "travel",
        "company": "Ингосстрах",
        "product": "ВЗР Путешественник",
        "rate_per_day": 65,
        "min_price": 600,
        "sum_coef": {30_000: 1.0, 50_000: 1.15, 100_000: 1.55},
        "features": "выезд врача на отдыхе, экстренная стоматология",
        "rating": "ruAA+",
    },
    {
        "kind": "travel",
        "company": "ЕРВ (Русское объединение)",
        "product": "ВЗР Премиум",
        "rate_per_day": 85,
        "min_price": 900,
        "sum_coef": {30_000: 1.0, 50_000: 1.1, 100_000: 1.4},
        "features": "самое широкое покрытие: аллергия, солнечные ожоги, задержка рейса от 3 ч",
        "rating": "ruA+",
    },

    # ------------------------------ ТРАНСПОРТ -------------------------------
    {
        "kind": "transport",
        "company": "Росгосстрах",
        "product": "КАСКО Авто",
        "rate": 0.045,
        "min_price": 5000,
        "features": "угон, ДТП, стихия; рассрочка 0%",
        "rating": "ruAA",
    },
    {
        "kind": "transport",
        "company": "Ингосстрах",
        "product": "КАСКО Плюс",
        "rate": 0.050,
        "min_price": 6000,
        "features": "+ ассистанс на дороге, подменный автомобиль",
        "rating": "ruAA+",
    },
    {
        "kind": "transport",
        "company": "АльфаСтрахование",
        "product": "КАСКО Гарант",
        "rate": 0.055,
        "min_price": 6500,
        "features": "+ полис ОСАГО в подарок, франшиза на выбор",
        "rating": "ruAAA",
    },

    # ------------------------------ МЕДИЦИНА --------------------------------
    {
        "kind": "med",
        "company": "Т-Страхование",
        "product": "ДМС Лайт",
        "rate_per_month": 950,
        "min_price": 950,
        "features": "терапевт, анализы, телемедицина",
        "rating": "A+",
    },
    {
        "kind": "med",
        "company": "СберСтрахование",
        "product": "ДМС Классик",
        "rate_per_month": 1100,
        "min_price": 1100,
        "features": "приём узких специалистов, скидка на лекарства",
        "rating": "ruAAA",
    },
    {
        "kind": "med",
        "company": "АльфаСтрахование",
        "product": "ДМС Комфорт",
        "rate_per_month": 1350,
        "min_price": 1350,
        "features": "+ стоматология, вакцинация, чекап раз в год",
        "rating": "ruAAA",
    },
]

KIND_NAMES = {
    "nedvizh": "Недвижимость",
    "travel": "Путешествие",
    "transport": "Транспорт",
    "med": "Медицина",
}


def _coef_for_sum(product, budget):
    coefs = product.get("sum_coef")
    if not coefs:
        return 1.0
    if budget <= 100_000:
        target = 30_000
    elif budget <= 300_000:
        target = 50_000
    else:
        target = 100_000
    return coefs.get(target, 1.0)


def calc_price(product, days, budget):
    kind = product["kind"]
    if kind in ("nedvizh", "transport"):
        price = product["rate"] * budget * (days / 365)
        return max(product["min_price"], round(price))
    if kind == "travel":
        price = product["rate_per_day"] * days * _coef_for_sum(product, budget)
        return max(product["min_price"], round(price))
    if kind == "med":
        months = max(1, math.ceil(days / 30))
        price = product["rate_per_month"] * months
        return max(product["min_price"], round(price))
    raise ValueError(f"Неизвестный вид страхования: {kind}")


def get_offers(kind, days, budget, limit=3, overshoot=1.2):
    offers = []
    for p in PRODUCTS:
        if p["kind"] != kind:
            continue
        price = calc_price(p, days, budget)
        if price <= budget * overshoot:
            offers.append({**p, "price": price})
    offers.sort(key=lambda o: o["price"])
    return offers[:limit]


def format_offers(kind, days, budget, offers):
    if not offers:
        return (
            f"К сожалению, под запрос «{KIND_NAMES.get(kind, kind)}», "
            f"срок {days} дн. и бюджет {budget:,} ₽ ничего не нашлось.\n"
            f"Попробуйте увеличить бюджет или сократить срок.".replace(",", " ")
        )

    lines = [
        f"🏆 Подборка по запросу: {KIND_NAMES.get(kind, kind)}, "
        f"срок {days} дн., сумма {budget:,} ₽".replace(",", " "),
        "",
    ]
    medals = ["1️⃣", "2️⃣", "3️⃣"]
    for i, o in enumerate(offers):
        lines.append(
            f"{medals[i] if i < len(medals) else str(i + 1) + '.'} "
            f"{o['company']} — «{o['product']}» — {o['price']:,} ₽".replace(",", " ")
        )
        lines.append(f"    ✅ {o['features']} (рейтинг {o['rating']})")
        lines.append("")

    best = offers[0]
    lines.append(
        f"💡 Выгоднее всего у «{best['company']}»: {best['price']:,} ₽.".replace(",", " ")
    )
    lines.append("")
    lines.append(f"⚠️ Цены актуальны на {ACTUAL_DATE} и не являются публичной офертой.")
    return "\n".join(lines)


if __name__ == "__main__":
    for k, d, b in [("travel", 14, 50_000), ("nedvizh", 365, 3_000_000),
                    ("transport", 365, 1_500_000), ("med", 90, 40_000)]:
        print("=" * 60)
        print(format_offers(k, d, b, get_offers(k, d, b)))
        print()
