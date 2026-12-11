# Task Tracker API

REST API для личного трекера задач: регистрация, JWT-авторизация и CRUD задач.
Каждый пользователь видит и меняет только свои задачи.

## Стек

- Python 3.12, FastAPI, Pydantic
- PostgreSQL 16, SQLAlchemy 2.0, Alembic (миграции)
- JWT-авторизация, хэширование паролей Argon2
- Docker, Docker Compose

## Возможности

- Регистрация и вход (`/auth/register`, `/auth/login`, `/auth/me`)
- CRUD задач со статусами `todo`, `in_progress`, `done`
- Изоляция данных: чужая задача возвращает 404
- Миграции базы применяются автоматически при старте
- Интерактивная документация (Swagger UI)

## Старт

Нужен установленный [Docker](https://www.docker.com/products/docker-desktop/).

1. Клонируйте репозиторий:
   *bash
   git clone https://github.com/ВАШ_ЛОГИН/task-tracker.git
   cd task-tracker
   ```
2. Создайте файл `.env` по образцу `.env.example` и заполните значения:
   *bash
   cp .env.example .env
   ```
   Сгенерировать значения можно так:
   *bash
   python -c "import secrets; print(secrets.token_hex(32))" | py -c "import secrets; print(secrets.token_hex(32))"
   ```
3. Запустите:
   *bash
   docker compose up --build
   ```
4. Откройте документацию: http://localhost:8000/docs

Остановить: `docker compose down` (данные сохраняются), с удалением данных: `docker compose down -v`.

## Пример использования

1. `POST /auth/register` с телом `{"email": "me@example.com", "password": "password123"}`
2. Нажмите **Authorize** в Swagger и введите email и пароль
3. `POST /tasks` с телом `{"title": "Buy milk"}`
4. `GET /tasks`: список ваших задач

## Структура проекта

```
app/
  main.py        эндпоинты
  models.py      модели SQLAlchemy
  schemas.py     схемы Pydantic
  security.py    хэширование паролей, JWT
  deps.py        зависимость get_current_user
  database.py    подключение к БД
alembic/         миграции
compose.yaml     API + PostgreSQL
Dockerfile
```

## Планы

- Фильтрация и пагинация задач
- Тесты на pytest
- CI в GitHub Actions