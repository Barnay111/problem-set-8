# Problem Set 8 — ООП и тесты

Автор: Barnay111

| Файл | Что внутри |
|---|---|
| `jar.py` | класс `Jar` — банка для печенья с вместимостью, `deposit`/`withdraw` и проверкой аргументов |
| `seasons.py` | ввод даты рождения `YYYY-MM-DD`, подсчёт прожитых минут и вывод их словами через `inflect` |
| `test_jar.py`, `test_seasons.py` | тесты на `pytest` (с `parametrize`) |

## Установка и запуск

```bash
pip install inflect pytest
python seasons.py   # Date of Birth: 2000-01-01
pytest
```
