# ДЗ-5 Django-1
Сделано Бюрчиев Тимуром БПИ 248

## Установка и запуск

### 1. Клонирование и переход в папку:
```bash
cd homeworks/hw-5-django-project-1
```


### 2. Создание виртуального окружения (если не через Docker):
```bash
python -m venv venv
source venv/bin/activate  # Для Mac/Linux
venv\Scripts\activate     # Для Windows
pip install -r requirements.txt
```


### 3. Запуск базы данных:
```bash
docker-compose up -d
```


### 4. Миграции и создание суперпользователя:

Выполните стандартные команды Django:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Или воспользуйтесь командами из `Makefile`:

```bash
make migrate
make superuser
```

### 5. Запуск сервера:

Запустите сервер разработки:

```bash
python manage.py runserver
```

Или через `Makefile`:

```bash
make run
```

---


## Проверка работы

* **Админка:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
* **Swagger:** [http://127.0.0.1:8000/swagger/](https://www.google.com/search?q=http://127.0.0.1:8000/swagger/)

Немного скринов на всякий случай (у меня все работало)
![img.png](images/img.png)
![img.png](images/img2.png)
![img.png](images/img3.png)
![img.png](images/img4.png)
![img.png](images/img5.png)