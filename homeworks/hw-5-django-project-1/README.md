# ДЗ-6 Django-2

Сделано Бюрчиевым Тимуром БПИ 248.

## Установка и запуск (Docker, предпочтительнее)

```bash
cd homeworks/hw-5-django-project-1
```
Я честно пробовал переименовать под hw-6, но у меня все ломалось, я не знал как исправить, поэтому вернул все в hw-5.

### 1. Сборка и запуск контейнеров:

```bash
docker-compose up --build -d
```

Миграции и наполнение мок-данными произойдут автоматически при старте контейнера `web`.


### 2. Создание суперпользователя:

```bash
docker exec -it hw6_web python manage.py createsuperuser
```

---

## Ручной запуск (без Docker)

### 1. Виртуальное окружение и зависимости:

```bash
python -m venv venv
source venv/bin/activate  
# venv\Scripts\activate для Windows
pip install -r requirements.txt
```

### 2. Миграции и запуск:

```bash
make migrate
make run
```

---

## Миграции и мок-данные

В проекте реализованы миграции данных для автоматического заполнения базы сущностями.
Инструкция по применению (если не через Docker):

```bash
python manage.py migrate

```

После выполнения в базе появятся тестовые пользователи, посты и комментарии.

---

## Проверка работы

Документация Swagger: [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/) 


Документация Redoc: [http://127.0.0.1:8000/redoc/](http://127.0.0.1:8000/redoc/#tag/posts/operation/posts_list)


Админ-панель: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) 


### Кастомные методы

Для получения агрегированных и легковесных данных реализованы следующие эндпоинты:

* Топ-5 обсуждаемых постов: [http://127.0.0.1:8000/api/posts/top_commented/](http://127.0.0.1:8000/api/posts/top_commented/)
* Легковесный список постов: [http://127.0.0.1:8000/api/posts/lightweight/](http://127.0.0.1:8000/api/posts/lightweight/)

![img_3.png](images/img_3.png)
![img_4.png](images/img_4.png)
![img_2.png](images/img_2.png)
![img.png](images/img.png)
![img_1.png](images/img_1.png)