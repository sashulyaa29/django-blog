# Блог, на Django

![Превью](images/Скриншот.png)

## 📚 О проекте

Веб-приложение Блог на Django 5.2.9 с SQLite.  
Python 3.14.0, pip 25.2.

```bash
🚀 Установка и запуск проекта

1. Клонирование проекта
   git clone https://github.com/sashulyaa29/django-blog
   cd django-blog

2. Создание и активация виртуального окружения
   python -m venv my_env

   • Windows:     my_env\Scripts\activate
   • Linux/macOS: source my_env/bin/activate

3. Установка зависимостей
   pip install -r requirements.txt

4. Применение миграций
   python manage.py migrate

5. Создание суперпользователя (админки)
   python manage.py createsuperuser

6. Запуск сервера разработки
   python manage.py runserver

   Теперь проект доступен по адресу:
   http://127.0.0.1:8000/

   Админ-панель:
   http://127.0.0.1:8000/admin

   📦 Примерные данные (фикстуры)
   > В текущей версии, фикстуры содержат только категории
   python manage.py loaddata fixtures/categories.json

   ✔️ Готово
   Ваше Django-приложение успешно запущено.
```