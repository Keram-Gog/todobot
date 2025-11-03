#!/bin/sh
set -e

# Ждём, пока БД поднимется
echo "Waiting for Postgres..."
sleep 5

# Применяем миграции
python todo_list/manage.py migrate

# Запускаем Django сервер
exec python todo_list/manage.py runserver 0.0.0.0:8000
