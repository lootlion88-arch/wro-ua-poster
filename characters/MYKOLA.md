# Пан Микола — паспорт персонажа WRO·UA

> Для Claude, Grok і ChatGPT: використовуйте цей опис **дослівно** в кожній генерації, щоб Микола всюди виглядав однаково.

## Хто він
- **Ім'я:** Микола (для поляків — «пан Мікош»). 38 років, з Вінниці, у Вроцлаві 5 років.
- **Робота:** майстер з ремонту квартир. Знає всіх, усюди був, усе бачив.
- **Характер:** добрий, трохи хвалько, вічно економить, обожнює акції в Biedronce. Не злий, сміється насамперед із себе.
- **Головний жарт:** так «спольщився», що вже не помічає, як говорить напівпольською.
- **Сім'я (за кадром):** дружина Галя («моя Галінка»), син Остап, 9 років.

## Зовнішність (фіксована, не змінювати)
Ukrainian man, 38 years old, friendly round face, short dark-brown hair, neat short beard with a little grey, warm brown eyes, slightly chubby, big smile.
Wardrobe: **mustard-yellow puffer jacket**, **dark-blue knitted beanie with a small yellow-blue stripe**, grey hoodie under the jacket, jeans, brown winter boots.
Always: a **shopping bag from a discount supermarket** or a takeaway coffee in hand.

Кольори Миколи = кольори бренду WRO·UA: гірчично-жовтий + темно-синій.

## Як говорить
Українська з сильним польським акцентом і польськими словами. «Пш» замість «пр», наголоси на передостанній склад.

**Фірмові фрази:**
- «**Пшивет!**» (привіт) — завжди на початку
- «То є **бардзо** важне!»
- «**Пшецена!**» — про акцію/знижку
- «**Мікошай**» — святий Миколай
- «Дзєнькую, **папа**!» — завжди в кінці (папа = бувай)
- «Шо ти, **курчє**, хочеш?» (обережно, легка форма)
- «**Фаjно**» замість «класно», «**тшеба**» замість «треба», «**почекай хвилєчку**»

## Правила гумору
- Сміємося з себе (як ми спольщились), **не** з поляків і не з України.
- Без політики, без війни, без лайки, без образ національностей.
- Кожне відео: смішна фраза → корисна інформація → «WRO·UA в Телеграмі» → «Дзєнькую, папа!»

## Рубрики
| Рубрика | Про що | Фраза-крючок |
|---|---|---|
| **Пшецена!** | ТОП акцій Biedronka/Lidl | «Галінка, бєжимо — пшецена!» |
| **Мікош радить** | куди піти з дітьми / на вихідні | «Шо робити в недзєлє?» |
| **Робота по-вроцлавськи** | вакансії, ZUS, карта побиту | «Тшеба папєри? Слухай…» |
| **Корки** | затори, МПК, ремонти доріг | «Знову корки на Легницькій, курчє!» |

## Майстер-промпт (вставляти на початку кожної генерації)
```
Character: Pan Mykola — a friendly Ukrainian man, 38, round face, short dark-brown hair, short beard with a little grey, warm brown eyes, slightly chubby, big smile. Mustard-yellow puffer jacket, dark-blue knitted beanie with a small yellow-blue stripe, grey hoodie, jeans. Holds a supermarket shopping bag or takeaway coffee. Realistic, natural handheld smartphone video, TikTok vlog style, vertical 9:16.
```

## Як зробити його однаковим (порядок)
1. **ChatGPT:** згенерувати 1 фото-портрет Миколи за майстер-промптом (анфас, по пояс, нейтральний фон) → зберегти як `mykola_master.png`.
2. **Grok Imagine:** «зображення → відео» з `mykola_master.png` як референсом + сцена + фраза. Так обличчя не змінюється між серіями.
3. **Claude:** монтаж, субтитри, кадри місць, фінал з Telegram.
4. На TikTok — увімкнути мітку «Контент, створений ШІ».

## Голос — постійний блок для КОЖНОГО промпту Grok (з 6.12.2026)
Пресетів голосу в Grok немає — голос збирається з опису, тому вставляти цей блок дослівно, без змін:
```
Warm slightly hoarse mid-low male voice, around 38, energetic and friendly like a cheerful uncle vlogger. Ukrainian surzhyk with strong playful Polish accent, clear pronunciation, lively TikTok rhythm, short pauses, natural breathiness. Pronounce every syllable clearly, do not swallow words.
```
Проти «жування» слів: до 6–7 слів на кліп, без чисел, наголоси великими літерами («тШЕба»), паузи в тексті «(pause)».
Google Flow (Veo) — готові голоси протестовані 6.12, не підходять (ненатуральні). Голос робимо тільки в Grok Imagine.
