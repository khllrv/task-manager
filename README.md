# Менеджер управления задачами

Учебный проект на Django 5.2. Управление персональным списком задач с авторизацией, CRUD, пагинацией и фильтрацией по статусу.

## Стек
- Python 3.11+
- Django 5.2
- SQLite
- HTML / CSS

## Локальный запуск

1. Создать и активировать виртуальное окружение:
   python -m venv venv
   source venv/Scripts/activate
2. Установить зависимости:
   pip install -r requirements.txt
3. Применить миграции:
   python manage.py migrate
4. Создать суперпользователя:
   python manage.py createsuperuser
5. Запустить сервер:
   python manage.py runserver
6. Открыть в браузере http://127.0.0.1:8000/

## Тестовые пользователи

Создаются через Django Admin (/admin/) или командой createsuperuser.

## Тесты

python manage.py test