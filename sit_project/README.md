# Порядок запуска приложения:  

## Поднять БД PostgreSQL в Docker:  
   ``` docker-compose up -d ```  
   
## Активировать виртуальное окружение(пример команд):  
 ```python -m venv env ```
 ```.\env\Scripts\activate ```  
 
## Установить нужные зависимости:  
 ```pip install -r requirements.txt ```   
 
## Применить миграции:   
 ```python manage.py migrate ```   
 
## Загрузить данные из CSV в базу( занимает около 1-1.5 минуты ):   
 ```python manage.py import_sales sales_data.csv ```   
 
## Запустить проект:   
 ```python manage.py runserver ```   
 
