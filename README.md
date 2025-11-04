# DolbejkaBot

Telegram-бот для проведения мини-турниров ⚽  
Автоматически подбирает пары команд, учитывает победы, поражения и историю матчей.

## 🚀 Запуск локально

```bash
pip install -r requirements.txt
python Dolbejka.py
```

Создай `.env` рядом с кодом и добавь туда:

```
BOT_TOKEN=твой_токен_из_BotFather
```

## ☁️ Деплой на Render

1. Создай репозиторий на GitHub и добавь туда файлы проекта.  
2. Перейди на [https://render.com](https://render.com).  
3. Нажми **New → Worker** и выбери свой репозиторий.  
4. В поле “Start Command” пропиши:  
   ```
   python Dolbejka.py
   ```
5. Добавь переменную окружения:
   ```
   BOT_TOKEN=твой_токен_из_BotFather
   ```
6. Нажми **Deploy** — и бот будет работать 24/7 🎯
