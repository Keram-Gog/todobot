FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /bot

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev curl \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt


FROM python:3.12-slim

ENV PATH="/home/app/.local/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /bot

COPY --from=builder /root/.local /home/app/.local
COPY ./bot /bot

RUN useradd -m app
USER app

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s \
  CMD pgrep -f run_bot.py || exit 1

CMD ["python", "bot/run_bot.py"]
