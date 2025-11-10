# TodoBot — Telegram Task Manager

**TodoBot** — это система управления задачами, объединяющая:
- Telegram-бота (на `aiogram`)
- Django REST API
- Celery воркер для фоновых уведомлений
- PostgreSQL базу данных
- Redis брокер сообщений
- Docker Compose для контейнеризации

---

## Архитектура проекта

![Архитектурная диаграмма](image.png)

---

## Технологический стек

| Компонент | Используемое решение |
|------------|----------------------|
| Язык | Python 3.12 |
| Web API | Django + Django REST Framework |
| Telegram Bot | aiogram / aiogram_dialog |
| Брокер сообщений | Redis |
| Очереди и задачи | Celery |
| База данных | PostgreSQL |
| Контейнеризация | Docker, Docker Compose |
| Планировщик задач | Celery Beat |
| Тестирование | Pytest |

---

## Структура каталогов
```bash
todo_p/
├── bot/
│   ├── Dockerfile
│   ├── run_bot.py
│   ├── dialogs/
│   │   ├── getters.py
│   │   ├── windows.py
│   │   └── __init__.py
│   ├── utils/
│   │   ├── api_client.py
│   │   └── __init__.py
│   └── tests/
│       └── test_bot.py
│
├── todo_list/  
│   ├── Dockerfile
│   ├── manage.py
│   ├── pytest.ini
│   ├── start.sh
│   ├── tasks_todo/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── signals.py
│   │   ├── tasks.py
│   │   ├── urls.py
│   │   ├── utils.py
│   │   ├── views.py
│   │   └── __init__.py
│   ├── tests/
│   │   ├── test_api.py
│   │   └── test_signals_tasks.py
│   └── todo_list/
│       ├── asgi.py
│       ├── celery.py
│       ├── settings.py
│       ├── urls.py
│       ├── wsgi.py
│       └── __init__.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yaml
├── Component Diagram.plantuml
├── image.png
├── README.md
└── requirements.txt

```

---

## Запуск проекта

### 1. Клонировать репозиторий
```bash
git clone https://github.com/Keram-Gog/todobot.git
cd todobot
```
### 2. Создать .env файл

Скопировать пример и внести свои значения:
```bash
cp .env.example .env
```
### 3. Собрать и запустить контейнеры
```bash
docker compose up --build
```

### 4. Проверить работу API
``` bash
curl http://localhost:8000/api/tasks/
```
### 5. Если нужно, то запустить бота вручную
```bash
docker compose run bot
```

---

##  Команды Makefile

| Команда | Описание |
|----------|-----------|
| `make build` | Собрать все контейнеры |
| `make up` | Запустить проект |
| `make down` | Остановить и удалить контейнеры |
| `make logs` | Просмотреть логи всех сервисов |
| `make test` | Запустить тесты Pytest |
| `make lint` | Проверить код линтером |
| `make diagram` | Сгенерировать PNG из PlantUML файла |

---

##  Частые проблемы и решения

| Проблема | Возможная причина | Решение |
|-----------|------------------|----------|
| `django.db.utils.OperationalError: could not connect to server` | Контейнер PostgreSQL не успел подняться | Перезапустить: `docker compose up` |
| `ModuleNotFoundError: tasks_todo` | Неправильный PYTHONPATH | Убедитесь, что `todo_list` добавлен в `INSTALLED_APPS` |
| `Bot API token not found` | Не задан `BOT_TOKEN` в `.env` | Добавьте `BOT_TOKEN=<ваш_токен>` |
| `redis.exceptions.ConnectionError` | Redis не запущен | Запустить сервис: `docker compose up redis` |
