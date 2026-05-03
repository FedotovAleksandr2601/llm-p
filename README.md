# llm-p

FastAPI-сервис с JWT-аутентификацией, SQLite и проксированием запросов к LLM через OpenRouter.

## Цель проекта

Разработать защищённое API для работы с большой языковой моделью через OpenRouter с использованием:
- FastAPI
- JWT authentication
- SQLite
- SQLAlchemy
- разделения приложения на слои: API → UseCases → Repositories → DB / Services

## Стек технологий

- Python 3.13
- FastAPI
- SQLAlchemy 2.0
- SQLite
- Pydantic
- pydantic-settings
- python-jose
- passlib + bcrypt
- httpx
- Ruff
- uv

## Структура проекта

```text
llm-p/
├── app/
│   ├── api/
│   │   ├── deps.py
│   │   ├── routes_auth.py
│   │   └── routes_chat.py
│   ├── core/
│   │   ├── config.py
│   │   ├── errors.py
│   │   └── security.py
│   ├── db/
│   │   ├── base.py
│   │   ├── models.py
│   │   └── session.py
│   ├── repositories/
│   │   ├── chat_messages.py
│   │   └── users.py
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── chat.py
│   │   └── user.py
│   ├── services/
│   │   └── openrouter_client.py
│   ├── usecases/
│   │   ├── auth.py
│   │   └── chat.py
│   ├── __init__.py
│   └── main.py
├── .env
├── app.db
├── pyproject.toml
└── README.md
```

## Установка и запуск

### 1. Создание проекта и окружения

```bash
uv init
uv venv
source .venv/bin/activate
```

### 2. Установка зависимостей

Зависимости указаны в `pyproject.toml`.

Если есть проблемы с `uv`, можно установить так:

```bash
pip install fastapi uvicorn[standard] sqlalchemy aiosqlite pydantic[email] pydantic-settings python-jose[cryptography] passlib[bcrypt] httpx python-multipart greenlet bcrypt==4.3.0 ruff
```

### 3. Настройка `.env`

Создать файл `.env` в корне проекта:

```env
APP_NAME=llm-p
ENV=local

JWT_SECRET=change_me_super_secret
JWT_ALG=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

SQLITE_PATH=./app.db

OPENROUTER_API_KEY=YOUR_KEY_HERE
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=openrouter/free
OPENROUTER_SITE_URL=https://example.com
OPENROUTER_APP_NAME=llm-fastapi-openrouter
```

### 4. Запуск приложения

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

После запуска:
- Swagger UI: http://0.0.0.0:8000/docs
- Healthcheck: http://0.0.0.0:8000/health

## Реализованные возможности

- Регистрация пользователя
- Логин пользователя и получение JWT access token
- Защищённый эндпоинт `/auth/me`
- Авторизация через Swagger Authorize
- Запрос к LLM через OpenRouter по эндпоинту `POST /chat`
- Сохранение истории сообщений в SQLite
- Получение истории по `GET /chat/history`
- Очистка истории по `DELETE /chat/history`

## Эндпоинты

### Auth
- `POST /auth/register` — регистрация
- `POST /auth/login` — логин и получение JWT
- `GET /auth/me` — профиль текущего пользователя

### Chat
- `POST /chat` — отправка запроса в LLM
- `GET /chat/history` — история сообщений текущего пользователя
- `DELETE /chat/history` — очистка истории

### Service
- `GET /health` — проверка состояния сервиса

## Проверка качества кода

```bash
ruff check
```

Результат:

```bash
All checks passed!
```

## Демонстрация работы

### 1. Регистрация пользователя
Использован email формата `student_surname@email.com`.

![Регистрация](./screens/register.png)

### 2. Логин и получение JWT
![Логин](./screens/login.png)

### 3. Авторизация через Swagger
![Authorize](./screens/authorize.png)

### 4. Запрос к LLM через POST /chat
![POST /chat](./screens/chat_post.png)

### 5. История сообщений через GET /chat/history
![GET /chat/history](./screens/history_get.png)

### 6. Очистка истории через DELETE /chat/history
![DELETE /chat/history](./screens/history_delete.png)

## Примечание

Изначально в настройках использовалась модель `stepfun/step-3.5-flash:free`, указанная в задании, но на момент проверки OpenRouter возвращал ошибку `No endpoints found`. Для демонстрации работоспособности был использован `openrouter/free`, что позволило корректно выполнить запросы к LLM через OpenRouter.