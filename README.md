1. Создать и активировать виртуальное окружение
python3 -m venv venv
source venv/bin/activate

2. Установить библиотеки
pip install django djangorestframework drf-yasg psycopg2-binary django-dotenv

3. Создать `.env` файл (см. `.env.example`)

4. Создать базу данных PostgreSQL

5. Применить миграции
python manage.py migrate

6. Запустить сервер
python manage.py runserver

Swagger: http://127.0.0.1:8000/swagger/
