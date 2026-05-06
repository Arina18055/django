# Django Blog инструкция

Этот репозиторий содержит учебный проект блога на Django, собранный по структуре задания из курса **«Технологии и методы разработки Web‑систем»**.

В проекте реализованы основные части, которые требуются по методичке:
- создание проекта `blog_project` и приложения `blog`;
- модель `Post` для записей блога;
- маршруты для главной страницы и административной панели;
- вывод постов через `ListView`;
- регистрация модели в админке;
- шаблоны `base.html` и `home.html`;
- кастомный шаблонный фильтр `as_dict` для debug;
- конфиг для запуска с PostgreSQL через Docker Compose.

## Что есть в проекте

### Основной функционал
- главная страница блога по адресу `/`;
- административная панель Django по адресу `/admin/`;
- модель `Post` с полями:
  - `title` - заголовок;
  - `author` - автор;
  - `body` - содержимое;
- вывод всех записей на главной странице;
- возможность создавать посты через админку;
- фильтр `as_dict` для отладки шаблонов.

### Что используется
- **Django 3.1**;
- **SQLite** - для локального запуска по умолчанию;
- **PostgreSQL** - для запуска через Docker Compose;
- **Python 3.9** - рекомендуемая версия для этого проекта.

## Структура проекта

```text
blog/
├─ admin.py
├─ apps.py
├─ models.py
├─ tests.py
├─ urls.py
├─ views.py
├─ migrations/
└─ templatetags/
   ├─ __init__.py
   └─ debug.py

blog_project/
├─ settings.py
├─ urls.py
├─ asgi.py
└─ wsgi.py

templates/
├─ base.html
├─ home.html
└─ post_detail.html

manage.py
requirements.txt
Dockerfile
docker-compose.yml
.env.example
README.md
```