# Problem Set 8 — ООП и тесты

Автор: Barnay111

| Файл | Что внутри |
|---|---|
| `jar.py` | класс `Jar` — банка для печенья: `deposit`, `withdraw`, `capacity`, `size` |
| `seasons.py` | ввод даты рождения `YYYY-MM-DD` → прожитые минуты словами (через `inflect`) |
| `test_jar.py`, `test_seasons.py` | тесты на `pytest` |

## Архитектура (SOLID)

**jar.py**
- **S** — проверка чисел (`CountValidator`) и отображение (`CookieRenderer`)
  вынесены из `Jar`.
- **O** — другой вид банки — новый рендерер, `Jar` не меняется.
- **L** — `JarError` наследует `ValueError`, как требует условие.
- **I/D** — `Jar` зависит от абстракции `Renderer` с одним методом `render()`.

**seasons.py**
- **S** — `DateParser`, `MinutesCalculator`, `MinutesFormatter` — по одной задаче.
- **O** — другой формат даты или язык вывода = новый класс.
- **L** — `SystemClock` и `FixedClock` взаимозаменяемы.
- **I** — `Clock.today()` и `NumberSpeller.spell()` — интерфейсы из одного метода.
- **D** — калькулятор и форматтер получают зависимости через конструктор,
  сборка происходит в `main()`; в тестах подставляются фиксированные часы.

## Установка и запуск

```bash
pip install inflect pytest
python seasons.py   # Date of Birth: 2000-01-01
pytest test_jar.py test_seasons.py
```
