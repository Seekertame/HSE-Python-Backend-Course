# HW-04 Flask project
Сделал Бюрчиев Тимур, БПИ 248

## Установка и запуск

Перейдите в директорию проекта:
```bash
cd homeworks/hw-4-flask-project
````

Создайте виртуальное окружение и установите зависимости:

```bash
make venv
make install
```

Запустите сервер:

```bash
make run
```

После запуска сервер доступен по адресу:

* `http://127.0.0.1:5000`

### Проверка ручек (в браузере)

* `GET /` должен вернуть строку `My server`
* `GET /author` должен вернуть JSON с полями `name`, `course`, `age`
* `GET /sum?a=1&b=2` должен вернуть `{"sum": 3}`
* `GET /sum?a=1` должен вернуть `{"sum": null}` (если отсутствует один из параметров)

#### Скриншоты проверки ручек

![img.png](images/img.png)
![img.png](images/img_author.png)
![img.png](images/img_sum_ab.png)
![img.png](images/img_sum_null.png)

## Проверка через curl

Откройте второй терминал (пока сервер запущен) и выполните:

```bash
curl -s http://127.0.0.1:5000/
echo
curl -s http://127.0.0.1:5000/author
echo
curl -s "http://127.0.0.1:5000/sum?a=1&b=2"
echo
curl -s "http://127.0.0.1:5000/sum?a=1"
echo
```

Ожидаемые результаты:

* `/` : `My server`
* `/author` : JSON с полями `name`, `course`, `age`
* `/sum?a=1&b=2` : `{"sum": 3}`
* `/sum?a=1` : `{"sum": null}`

## Тесты

Запуск тестов:

```bash
make test
```

Ожидается, что все тесты будут `PASSED`.

#### Скриншот результата тестов

![img.png](images/img_make_test.png)

## Очистка окружения

Удалить виртуальное окружение:

```bash
make clear
```
