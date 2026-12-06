#!/usr/bin/env python3
"""Генератор index.html для УМАР FOOD (100% Халал)."""

import html as html_lib
import json
from pathlib import Path

PHONE = "996707700572"
PHONE_DISPLAY = "+996 707 700 572"
INSTAGRAM_HANDLE = "ymar_food"
ADDRESS = "ул. Жусупа Абдрахманова, 194, Бишкек"
HOURS = "ежедневно 11:00 – 23:45"

CATEGORIES = [
    ("all", "Всё"),
    ("combo", "Комбо"),
    ("wings", "Крылышки"),
    ("shawarma", "Шаурма"),
    ("burgers", "Бургеры"),
    ("pizza", "Пицца"),
    ("ramen", "Рамён"),
    ("snacks", "Закуски и соусы"),
    ("drinks", "Напитки"),
]

# Формат элемента:
# {
#   "name": str,
#   "desc": str,
#   "price": int | dict[str, int],  # для пиццы: {"30 см": 450, "35 см": 550}
#   "img": str,
#   "badge": str | None,
#   "options": list[tuple[str | None, list[str]]],  # группы опций (заголовок, список значений)
# }
MENU = {
    "combo": [
        {
            "name": "Комбо MAX",
            "desc": "Крылышки 30 шт, пицца 35 см на выбор, фри большое, Пепси 2×1 л, соус на вкус",
            "price": 1999,
            "img": "combo_max.jpg",
            "badge": "ХИТ",
            "options": [
                ("Крылышки", ["Обычные", "Острые"]),
                ("Пицца 35 см", ["Пепперони", "Куриная", "Маргарита", "Ассорти"]),
                ("Соус", ["Сырный", "Барбекю", "Кетчуп", "Кисло-сладкий", "Чесночный"]),
            ],
        },
        {
            "name": "Комбо Семейный",
            "desc": "Пицца 30 см на выбор, крылышки 21 шт, наггетсы, Пепси 2×1 л, фри большое, кесадилья 2 шт",
            "price": 1990,
            "img": "combo_family.jpg",
            "badge": None,
            "options": [
                ("Крылышки", ["Обычные", "Острые"]),
                ("Пицца 30 см", ["Пепперони", "Куриная", "Маргарита", "Ассорти"]),
            ],
        },
        {
            "name": "Комбо 50 крылышек",
            "desc": "Крылышки 50 шт, Пепси 2×1 л, фри большое",
            "price": 2000,
            "img": "combo_50wings.jpg",
            "badge": None,
            "options": [("Крылышки", ["Обычные", "Острые"])],
        },
        {
            "name": "Баскет Микс",
            "desc": "Крылышки 15 шт, наггетсы 12 шт, фри большое, Pepsi 1.5 л, 3 соуса (сырный, чесночный, кетчуп)",
            "price": 1100,
            "img": "basket_mix.jpg",
            "badge": None,
            "options": [("Крылышки", ["Обычные", "Острые"])],
        },
        {
            "name": "Супер Комбо",
            "desc": "Крылышки 16 шт, фри большое, Пепси 1 л",
            "price": 800,
            "img": "super_combo.jpg",
            "badge": None,
            "options": [("Крылышки", ["Обычные", "Острые"])],
        },
        {
            "name": "Комбо Студенческий",
            "desc": "Бургер 2 шт, крылышки 4 шт, Пепси 0.5 л × 2 шт",
            "price": 600,
            "img": "combo_student.jpg",
            "badge": None,
            "options": [("Крылышки", ["Обычные", "Острые"])],
        },
        {
            "name": "Мини Баскет Микс",
            "desc": "Крылышки 6 шт, наггетсы 6 шт, фри маленькое, Pepsi 0.5 л, 2 соуса (сырный, чесночный)",
            "price": 550,
            "img": "basket_mix.jpg",
            "badge": None,
            "options": [("Крылышки", ["Обычные", "Острые"])],
        },
        {
            "name": "Комбо Рамен",
            "desc": "Рамен с курицей (сырный или сливочный), крылышки 4 шт, Pepsi 0.5 л",
            "price": 399,
            "img": "combo_ramen.jpg",
            "badge": None,
            "options": [
                ("Рамен", ["Сырный", "Сливочный"]),
                ("Крылышки", ["Обычные", "Острые"]),
            ],
        },
    ],
    "wings": [
        {
            "name": "Крылышки 6 шт + 1 соус",
            "desc": "Хрустящие куриные крылышки, острые или обычные на выбор",
            "price": 230,
            "img": "krylyshki_4.jpg",
            "badge": None,
            "options": [("Вкус", ["Обычные", "Острые"])],
        },
        {
            "name": "Крылышки 10 шт + 1 соус",
            "desc": "Хрустящие куриные крылышки, острые или обычные на выбор",
            "price": 380,
            "img": "krylyshki_8.jpg",
            "badge": None,
            "options": [("Вкус", ["Обычные", "Острые"])],
        },
        {
            "name": "Крылышки 15 шт + 2 соуса",
            "desc": "Хрустящие куриные крылышки, острые или обычные на выбор",
            "price": 570,
            "img": "krylyshki_12.jpg",
            "badge": None,
            "options": [("Вкус", ["Обычные", "Острые"])],
        },
        {
            "name": "Крылышки 21 шт + 2 соуса",
            "desc": "Хрустящие куриные крылышки, острые или обычные на выбор",
            "price": 800,
            "img": "krylyshki_20.jpg",
            "badge": None,
            "options": [("Вкус", ["Обычные", "Острые"])],
        },
        {
            "name": "Крылышки 30 шт + 3 соуса",
            "desc": "Хрустящие куриные крылышки, острые или обычные на выбор",
            "price": 1100,
            "img": "krylyshki_30.jpg",
            "badge": "Выгодно",
            "options": [("Вкус", ["Обычные", "Острые"])],
        },
    ],
    "shawarma": [
        {
            "name": "Шаурма Классическая",
            "desc": "Вся шаурма готовится только с курицей",
            "price": 230,
            "img": "standart_shaurma.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Шаурма с сыром",
            "desc": "Сочная курица, свежие овощи и сыр в лаваше",
            "price": 260,
            "img": "maksi_shaurma_syr.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Шаурма Запечённая, обычная",
            "desc": "Запечённая шаурма только с курицей",
            "price": 240,
            "img": "mini_shaurma.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Шаурма Запечённая, с сыром",
            "desc": "Запечённая шаурма с курицей и сыром",
            "price": 270,
            "img": "maksi_shaurma.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Шаурма По-французски",
            "desc": "Запечённая в лаваше с сыром сверху, готовится только с курицей",
            "price": 300,
            "img": "maksi_shaurma_syr.jpg",
            "badge": "Хит",
            "options": [],
        },
    ],
    "burgers": [
        {
            "name": "Чикен бургер",
            "desc": "Хрустящая куриная котлета, свежие овощи и фирменный соус",
            "price": 200,
            "img": "shkolnyy_burger.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Чикен бургер с сыром",
            "desc": "Хрустящая куриная котлета с расплавленным сыром и овощами",
            "price": 230,
            "img": "chiken_burger.jpg",
            "badge": None,
            "options": [],
        },
    ],
    "pizza": [
        {
            "name": "Пицца Пепперони",
            "desc": "Колбаса пепперони (халал), моцарелла, томатный соус",
            "price": {"30 см": 450, "35 см": 550},
            "img": "peperoni.jpg",
            "badge": "Хит",
            "options": [],
        },
        {
            "name": "Пицца Куриная",
            "desc": "Нежное куриное филе, томаты, моцарелла",
            "price": {"30 см": 450, "35 см": 550},
            "img": "kurinyy_pizza.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Пицца Маргарита",
            "desc": "Спелые томаты, моцарелла, ароматный базилик",
            "price": {"30 см": 450, "35 см": 550},
            "img": "margarita.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Пицца Ассорти",
            "desc": "Фирменное ассорти начинок под сыром моцарелла",
            "price": {"30 см": 450, "35 см": 550},
            "img": "sochnyy_burger_pizza.jpg",
            "badge": None,
            "options": [],
        },
    ],
    "ramen": [
        {
            "name": "Рамён в сырном соусе",
            "desc": "Рамён с курицей в насыщенном сырном соусе",
            "price": 220,
            "img": "ramen_cheese.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Рамён в сливочном соусе",
            "desc": "Рамён с курицей в нежном сливочном соусе",
            "price": 220,
            "img": "ramen_creamy.jpg",
            "badge": None,
            "options": [],
        },
    ],
    "snacks": [
        {
            "name": "Фри маленькое (160 г)",
            "desc": "Хрустящий золотистый картофель фри",
            "price": 120,
            "img": "kartoshka_fri.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Фри большое (260 г)",
            "desc": "Большая порция хрустящего картофеля фри",
            "price": 180,
            "img": "kartoshka_fri.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Наггетсы (8 шт)",
            "desc": "Хрустящие куриные наггетсы (8 штук)",
            "price": 160,
            "img": "naggets.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Кесадилья",
            "desc": "Хрустящая тортилья с курицей и расплавленным сыром",
            "price": 200,
            "img": "kesadilya.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Соус (25 г)",
            "desc": "Сырный, барбекю, кетчуп, кисло-сладкий или чесночный",
            "price": 30,
            "img": "sousy.svg",
            "badge": None,
            "options": [
                ("Вкус", ["Сырный", "Барбекю", "Кетчуп", "Кисло-сладкий", "Чесночный"])
            ],
        },
    ],
    "drinks": [
        {
            "name": "Чай (стакан)",
            "desc": "Горячий ароматный чай",
            "price": 20,
            "img": "tea.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Кофе 3 в 1 / Капучино",
            "desc": "Горячий кофе или нежный капучино на выбор",
            "price": 60,
            "img": "coffee.jpg",
            "badge": None,
            "options": [("Напиток", ["Кофе 3 в 1", "Капучино"])],
        },
        {
            "name": "Пепси 0.5 л",
            "desc": "Охлаждённый газированный напиток",
            "price": 70,
            "img": "pepsi.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Пепси 1 л",
            "desc": "Охлаждённый газированный напиток",
            "price": 120,
            "img": "pepsi.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Пепси 1.5 л",
            "desc": "Охлаждённый газированный напиток",
            "price": 160,
            "img": "pepsi.jpg",
            "badge": None,
            "options": [],
        },
        {
            "name": "Пепси 2 л",
            "desc": "Охлаждённый газированный напиток",
            "price": 200,
            "img": "pepsi.jpg",
            "badge": None,
            "options": [],
        },
    ],
}


def render_options(options: list[tuple[str | None, list[str]]]) -> str:
    """Рендерит группы пилюль выбора опций внутри карточки товара."""
    if not options:
        return ""
    blocks = []
    for label, values in options:
        pills = "".join(
            f'<span class="opt-pill{" active" if idx == 0 else ""}" data-opt="{html_lib.escape(val)}">{html_lib.escape(val)}</span>'
            for idx, val in enumerate(values)
        )
        label_html = f'<span class="option-label">{html_lib.escape(label)}</span>' if label else ""
        blocks.append(f'<div class="option-group">{label_html}<div class="sizes">{pills}</div></div>')
    return "\n          ".join(blocks)


def render_cards() -> str:
    """Генерирует HTML-карточки всех позиций меню."""
    chunks = []
    for cat, items in MENU.items():
        for item in items:
            name = html_lib.escape(item["name"])
            desc = html_lib.escape(item["desc"])
            img = html_lib.escape(item["img"])
            badge_html = (
                f'<span class="badge">{html_lib.escape(item["badge"])}</span>'
                if item["badge"]
                else ""
            )
            extra_class = " combo" if cat == "combo" else ""
            price = item["price"]

            if isinstance(price, dict):
                prices_json = html_lib.escape(json.dumps(price, ensure_ascii=False))
                data_prices_attr = f" data-prices='{prices_json}'"
                size_pills = "".join(
                    f'<span class="size-pill{" active" if idx == 0 else ""}" data-size="{html_lib.escape(sz)}">{html_lib.escape(sz)}</span>'
                    for idx, sz in enumerate(price.keys())
                )
                size_html = f'<div class="option-group"><span class="option-label">Размер</span><div class="sizes">{size_pills}</div></div>'
                first_price = next(iter(price.values()))
                price_html = f'{first_price} <span class="unit">сом</span>'
            else:
                data_prices_attr = ""
                size_html = ""
                price_html = f'{price} <span class="unit">сом</span>'

            options_html = render_options(item["options"])
            controls_html = "\n          ".join(x for x in (size_html, options_html) if x)

            chunks.append(
                f'''        <div class="menu-card{extra_class}" data-cat="{cat}"{data_prices_attr}>
          <div class="card-img-wrapper"><img src="menu/{img}" alt="{name}"></div>{badge_html}
          <h3>{name}</h3>
          <p class="desc">{desc}</p>
          {controls_html}
          <div class="bottom"><span class="price">{price_html}</span><button class="btn-cart" aria-label="Добавить в корзину">+</button></div>
        </div>'''
            )
    return "\n".join(chunks)


def build_html() -> str:
    tabs_html = "\n        ".join(
        f'<button class="tab{" active" if idx == 0 else ""}" data-cat="{slug}">{html_lib.escape(title)}</button>'
        for idx, (slug, title) in enumerate(CATEGORIES)
    )
    cards_html = render_cards()

    return f'''<!DOCTYPE html>
<html lang="ru">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="УМАР FOOD (100% Халал) — комбо, крылышки, шаурма, бургеры, пицца, рамён с курицей. Бишкек, {ADDRESS}.">
  <title>УМАР FOOD (100% Халал) — Бишкек</title>
  <link rel="stylesheet" href="style.css">
  <link rel="icon" href="menu/logo.jpg" type="image/jpeg">
</head>

<body>
  <!-- ANIMATED FOOD BACKGROUND -->
  <div class="food-bg" aria-hidden="true">
    <div class="food-item" style="--x:5%;--y:10%;--dur:18s;--del:0s;--size:40px"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M2 15h20v1c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2v-1zm0-3c0-4.42 4.03-8 9-8h2c4.97 0 9 3.58 9 8H2zm1 1h18v1H3v-1z" /></svg></div>
    <div class="food-item" style="--x:15%;--y:70%;--dur:22s;--del:-3s;--size:35px"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2L4 20h3l2-6h6l2 6h3L12 2zm0 6l2.5 6h-5L12 8z" /></svg></div>
    <div class="food-item" style="--x:25%;--y:30%;--dur:20s;--del:-6s;--size:50px"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9v-2h2v2zm0-4H9V8h2v4zm4 4h-2v-2h2v2zm0-4h-2V8h2v4z" /></svg></div>
    <div class="food-item" style="--x:35%;--y:85%;--dur:25s;--del:-2s;--size:32px"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 2v2H6v6c0 2.21 1.79 4 4 4h4c2.21 0 4-1.79 4-4V4h-2V2H8zm2 12V4h4v10h-4zM6 18h12v2H6z" /></svg></div>
    <div class="food-item" style="--x:55%;--y:60%;--dur:23s;--del:-4s;--size:44px"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M2 15h20v1c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2v-1zm0-3c0-4.42 4.03-8 9-8h2c4.97 0 9 3.58 9 8H2zm1 1h18v1H3v-1z" /></svg></div>
    <div class="food-item" style="--x:75%;--y:75%;--dur:17s;--del:-1s;--size:36px"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 18c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm0-14C5.9 4 5 4.9 5 6v8h2V6h10V4H7zm10 6H9v2h8v6H9v2h10V12c0-1.1-.9-2-2-2z" /></svg></div>
    <div class="food-item" style="--x:88%;--y:35%;--dur:24s;--del:-4s;--size:44px"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2L4 20h3l2-6h6l2 6h3L12 2zm0 6l2.5 6h-5L12 8z" /></svg></div>
  </div>

  <header class="header" id="header">
    <div class="container">
      <a href="#" class="logo">
        <img src="menu/logo.jpg" alt="УМАР FOOD" class="logo-img">
        УМАР<span>FOOD</span>
      </a>
      <nav class="nav-links" id="navLinks">
        <a href="#home">Главная</a>
        <a href="#menu">Меню</a>
        <a href="#contacts">Контакты</a>
        <a href="https://wa.me/{PHONE}" class="btn btn-primary" style="padding:9px 20px;font-size:.9rem" target="_blank">Заказать</a>
      </nav>
      <div class="burger-menu" id="burgerMenu"><span></span><span></span><span></span></div>
    </div>
  </header>

  <section class="hero" id="home">
    <div class="container">
      <div class="hero-content">
        <div class="hero-badge">100% Халал • Бишкек</div>
        <h1>УМАР <span class="hl">FOOD</span><br>вкус, который объединяет!</h1>
        <p>Сочные крылышки, горячие комбо, куриная шаурма, бургеры, пицца и сырный рамён. Работаем {HOURS}.</p>
        <div class="hero-buttons">
          <a href="#menu" class="btn btn-primary">Смотреть меню</a>
          <a href="https://wa.me/{PHONE}" class="btn btn-outline" target="_blank">WhatsApp &rarr;</a>
        </div>
        <div class="hero-meta">
          <span class="halal-pill">100% ХАЛАЛ</span>
          <span>📍 {ADDRESS}</span>
          <span>⏰ {HOURS}</span>
        </div>
      </div>
      <div class="hero-visual">
        <div class="hero-img-wrapper">
          <img src="menu/glavnoe_foto.jpg" alt="УМАР FOOD — Комбо, крылышки, бургеры и пицца" class="hero-img">
        </div>
      </div>
    </div>
  </section>

  <section class="menu-section" id="menu">
    <div class="container">
      <h2 class="section-title reveal">Меню УМАР FOOD</h2>
      <p class="section-sub reveal">100% Халал • Во всех комбо и порциях крылышек — острые или обычные на выбор</p>
      <div class="tabs reveal" id="tabs">
        {tabs_html}
      </div>
      <div class="menu-grid" id="menuGrid">
{cards_html}
      </div>
    </div>
  </section>

  <section class="contacts" id="contacts">
    <div class="container">
      <h2 class="section-title reveal">Контакты</h2>
      <p class="section-sub reveal">Заказывайте онлайн через корзину или пишите в WhatsApp!</p>
      <div class="contact-row reveal">
        <div class="contact-item">📍 {ADDRESS}</div>
        <div class="contact-item">⏰ {HOURS}</div>
        <a href="https://wa.me/{PHONE}" class="contact-item" target="_blank"><span class="icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg></span> {PHONE_DISPLAY}</a>
        <a href="tel:+{PHONE}" class="contact-item"><span class="icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg></span> Позвонить</a>
        <a href="https://instagram.com/{INSTAGRAM_HANDLE}" class="contact-item" target="_blank"><span class="icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></span> @{INSTAGRAM_HANDLE}</a>
      </div>
    </div>
  </section>

  <footer class="footer">
    <div class="container">
      <div class="footer-inner">
        <span class="footer-copy">&copy; 2026 УМАР FOOD (100% Халал). Все права защищены.</span>
        <div class="footer-socials">
          <a href="https://instagram.com/{INSTAGRAM_HANDLE}" target="_blank" aria-label="Instagram"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
          <a href="https://wa.me/{PHONE}" target="_blank" aria-label="WhatsApp"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg></a>
          <a href="tel:+{PHONE}" aria-label="Позвонить"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg></a>
        </div>
      </div>
    </div>
  </footer>

  <!-- CART UI -->
  <div class="cart-overlay" id="cartOverlay"></div>
  <div class="cart-sidebar" id="cartSidebar">
    <div class="cart-header">
      <h2>Корзина</h2>
      <button class="cart-close" id="cartClose" aria-label="Закрыть корзину">&#10005;</button>
    </div>
    <div class="cart-items" id="cartItems">
      <div class="cart-empty" style="display:flex;align-items:center;justify-content:center;gap:8px;">Корзина пуста <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"/></svg></div>
    </div>
    <div class="cart-footer">
      <div class="cart-total"><span>Итого:</span><span id="cartTotalPrice">0 сом</span></div>
      <div class="cart-input-group">
        <label for="cartAddress" class="cart-input-label">Адрес доставки</label>
        <input type="text" id="cartAddress" placeholder="Улица, дом, квартира..." class="cart-input">
      </div>
      <div class="cart-actions">
        <button class="btn-clear" id="btnClearCart" title="Очистить корзину" aria-label="Очистить корзину"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg></button>
        <button class="btn btn-primary btn-order btn-order-full" id="btnOrderWhatsapp">Оформить заказ</button>
      </div>
    </div>
  </div>

  <button class="cart-floating-btn" id="cartFloatingBtn" aria-label="Открыть корзину">
    <span class="cart-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"/></svg></span>
    <span class="cart-badge" id="cartBadge">0</span>
  </button>

  <script src="script.js"></script>
</body>

</html>
'''


if __name__ == "__main__":
    out_path = Path(__file__).resolve().parent / "index.html"
    out_path.write_text(build_html(), encoding="utf-8")
    print(f"Generated {out_path}")
