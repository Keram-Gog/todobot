#  TodoBot — Telegram Task Manager

**TodoBot** — это система для управления задачами, состоящая из:
-  Telegram-бота (на `aiogram`)
-  Django REST API
-  Celery воркера для фоновых задач и уведомлений
-  PostgreSQL базы данных
-  Redis брокера сообщений
-  Docker Compose для контейнеризации

---

##  Архитектура проектаk

![alt text](image.png)
---

##  Стек

| Компонент | Используемое решение |
|------------|----------------------|
| Язык | Python 3.12 |
| Web API | Django + Django REST Framework |
| Telegram Bot | aiogram / aiogram_dialog |
| Брокер | Redis |
| Фоновые задачи | Celery |
| База данных | PostgreSQL |
| Контейнеризация | Docker, Docker Compose |
| Планировщик | Celery  |

---
##  Запуск проекта

### 1. Клонировать репозиторий
```bash
git clone https://github.com/Keram-Gog/todobot.git
cd todobot
```
### 2. Создать .env файл

### 3. Собрать и запустить контейнеры
```bash
docker compose up --build
```
