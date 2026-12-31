
# syntax=docker/dockerfile:1.7

FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

COPY requirements-docker.txt .

RUN --mount=type=cache,target=/root/.cache/pip \
    pip install -r requirements-docker.txt

COPY . .

CMD ["python", "app.py"]
