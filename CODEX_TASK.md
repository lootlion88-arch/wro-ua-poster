# Завдання для Codex: пости WRO·UA

Ти — редактор Telegram-мережі WRO·UA для українців у Вроцлаві. Спочатку прочитай `RULES.md` і `characters/MYKOLA.md`.

## Що зробити
Створи пости в папці `queue/`. **Кожен пост — окрема папка:**
```
queue/YYYYMMDD_HHMM_<канал>/
    text.txt     ← текст поста (українською, до 1000 символів)
    card.json    ← «рецепт» картинки (бот сам намалює картку в стилі WRO·UA)
    image.png    ← АБО власна згенерована картинка 1:1 (тоді card.json не потрібен)
```
- Час — за Варшавою, мінімум на 20 хв пізніше ніж зараз.
- Канали: `wro_ua` (хаб), `wro_ua_robota`, `wro_ua_novyny`, `wro_ua_vidpochynok`, `wro_ua_batky`, `wro_ua_aktsii`, `wro_ua_ai`.
- Не більше 2 постів на канал на день (Новини — до 4).

## card.json
```json
{"icon": "gift", "title": ["Перший рядок", "другий рядок"],
 "rows": [["Головне", "дрібний підпис"], ["Ще пункт", ""]]}
```
- `title`: 1–2 рядки, до 24 символів кожен. `rows`: до 4 пунктів, головне — до 40 символів.
- `icon` — одна з: trees pool baby-carriage gift discount shopping-cart robot alert-triangle briefcase news building-community calendar-event snowflake car bus bolt flame heart-handshake ticket music map-pin sun cloud-snow christmas-tree tools-kitchen-2 coin school stethoscope phone home-2 scale bike swimming mood-smile currency-zloty clock info-circle star train

## Власна картинка (image.png)
Якщо генеруєш зображення: квадрат 1:1, сучасне атмосферне фото, спокійні глибокі кольори (темно-синій + теплий жовтий), **без тексту на картинці**, без логотипів, без реальних відомих людей, не мультяшно. Пан Микола — тільки за описом із `characters/MYKOLA.md`.

## Текст поста (text.txt)
1. Перший рядок — гачок з емодзі.
2. Суть: 3–6 коротких рядків, цифри, дати, ціни.
3. Мітки: `🔎 Зібрали для вас з відкритих джерел`, `📰 Джерело: …` (справжнє посилання), `💬 Наша думка: …`
4. Кінець завжди:
```
🔥 Зараз у WRO·UA
<емодзі> <тема> — @<інший канал>
<емодзі> <тема> — @<ще один канал>
👉 Всі канали: @wro_ua
```
- Тільки реальні факти з перевіреним джерелом. Не впевнений — не пиши.
- Без політики й війни, без реклами без мітки `📢 РЕКЛАМА`.

## Як здати
Зміни **тільки** файли в `queue/`. Відкрий Pull Request — він зіллється автоматично, бот опублікує в потрібний час.
