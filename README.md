# Двухсервисная система LLM-консультаций

## Архитектура
Система состоит из двух независимых сервисов:
- **Auth Service** (FastAPI, порт 8000) — регистрация, логин, выпуск JWT
- **Bot Service** (aiogram) — Telegram-бот с JWT-авторизацией и LLM-консультациями

## Принцип разделения
Auth Service управляет пользователями и выпускает JWT.
Bot Service доверяет только валидному JWT, не имеет доступа к базе пользователей.

## Сценарий работы
1. Пользователь регистрируется через Swagger (POST /auth/register)
2. Получает JWT через POST /auth/login
3. Отправляет токен боту: /token <jwt>
4. Задаёт вопросы — бот проверяет токен и возвращает ответ от LLM

## Асинхронная обработка
Запросы к LLM выполняются через Celery + RabbitMQ.
Redis используется для хранения токенов.
Контейнеризация: docker-compose.yml с Redis, RabbitMQ, auth_service, bot_service.

> **Примечание:** Демонстрация бота выполнена с хранением токенов в памяти (словарь Python) из-за отсутствия Docker на демонстрационной машине. В production-окружении используется Redis, что подтверждается кодом `app/infra/redis.py`, тестами с `fakeredis` и `docker-compose.yml`.

## Тестирование
- Auth Service: 8 тестов (модульные + интеграционные)
- Bot Service: 5 тестов (модульные + мок-тесты с fakeredis)

## Запуск
docker-compose up

## Скриншоты работы

### Auth Service (Swagger)
1. **Регистрация** — https://drive.google.com/file/d/1cBCkqVnDlElscC5Bwr74OrAvXAXjSsvT/view?usp=drive_link
2. **Логин (получение JWT)** — https://drive.google.com/file/d/1cPmBYWdhd8gk4YLjTKlQ6NRwe0tsABQ8/view?usp=drive_link
3. **Профиль (/auth/me)** — https://drive.google.com/file/d/1XXsRLfUAPE6M7DNewpvf-iwGu5X52bpn/view?usp=drive_link

### Telegram-бот
4. **Сохранение токена (/token) и диалог** — https://drive.google.com/file/d/1EEwteqtk2-1mzSDYER34okUh1s-EdTJK/view?usp=drive_link

### Тесты
5. **Auth Service (8 тестов)** — https://drive.google.com/file/d/1qI0TVWW2opq9qXx2Kxs7y6fZvtEO_8Bg/view?usp=drive_link
6. **Bot Service (5 тестов)** — https://drive.google.com/file/d/1HgMjLRzho3yKcQhR3WY4lolz8uqAfgn-/view?usp=drive_link

### Инфраструктура
7. **docker-compose.yml** — https://drive.google.com/file/d/1PJa3tyyGfdWfo_eHK-w_5YzLJ_HMBN53/view?usp=drive_link

**Выполнил:** Колесник М.А., mkolesnik260592@gmail.com, группа М25-555

---

# Двухсервисная система LLM-консультаций
