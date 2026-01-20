
## Порядок запуска приложения

1. **Поднять PostgreSQL в Docker**

   docker-compose up -d 

2. **Активировать виртуальное окружение**

python -m venv env
.\env\Scripts\activate

3. **Установить зависимости**

pip install -r requirements.txt

4. **Применить миграции**

python manage.py migrate

5. **Загрузить данные из CSV в базу**

python manage.py import_sales sales_data.csv

6. **Запустить Django-приложение**

python manage.py runserver