# Мини-приложение на Flask: Блог с аутентификацией

Функционал:
- Регистрация и вход с хешированием пароля (Werkzeug/Flask-Login)
- Проверка существующего пользователя (username/email уникальны)
- SQLite база данных через Flask‑SQLAlchemy
- Шаблоны Jinja2 (base + страницы)
- Создание постов авторизованными пользователями

## Быстрый старт

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export SECRET_KEY="замените-на-свой"  # Windows PowerShell: $env:SECRET_KEY="..."
python run.py
```

Откройте: http://127.0.0.1:5000

## Структура
```
app/
  __init__.py
  models.py
  auth.py
  main.py
  templates/
    base.html
    index.html
    login.html
    register.html
    create_post.html
  static/
    style.css
run.py
requirements.txt
```

> По умолчанию создаётся файл базы данных `instance/site.db` (через SQLite, см. конфиг). 
