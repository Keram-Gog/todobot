FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r /app/requirements.txt

COPY ./todo_list /app/todo_list

CMD ["sh", "/app/todo_list/start.sh"]
