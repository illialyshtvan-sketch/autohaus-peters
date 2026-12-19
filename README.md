# Autohaus Peters — сайт

Статичный сайт мастерской Autohaus Peters (Warendorf). Хостинг: GitHub Pages.

## Как устроено

- Все тексты и настройки — в `_build/build.py`.
- После правки запустить `python3 _build/build.py`. Скрипт заново соберёт все страницы (`index.html`, папки услуг, `sitemap.xml`, `robots.txt`, `404.html`).
- Стили: `assets/css/site.css`. Скрипт формы и меню: `assets/js/site.js`.
- Шрифты Unbounded и Manrope лежат в `assets/fonts` (лицензия OFL), с серверов Google ничего не грузится.
- Фото: `img/*.webp`; картинка для превью ссылок: `img/og.jpg`.

## Страницы

Главная, 8 страниц услуг (inspektion, tuev, autoreparatur, reifenwechsel, klimaservice, karosserie, hol-und-bringservice, hochzeitsauto), kontakt, impressum, datenschutz, 404.

## Перед запуском (после разговора с владельцем)

1. В Impressum и Datenschutz заменить все жёлтые пометки (`TODO(...)` в `build.py`) реальными данными.
2. Подключить свой домен: в `build.py` поменять `BASE`, в настройках GitHub Pages указать Custom domain.
3. Поставить `PREVIEW = False`. Пока стоит `True`, все страницы закрыты от индексации (noindex).
4. Форма: зарегистрировать почту мастерской на web3forms.com, ключ вставить в `FORM_KEY`. Без ключа форма открывает у посетителя почтовую программу с готовым письмом.
5. Заменить символические фото реальными.
