# Phone Address Service

Микросервис для хранения и управления связками "телефон-адрес" с кэшированием в Redis.

## Описание

- RESTful API на FastAPI
- PostgreSQL база данных для постоянного хранения
- Redis кэширование с TTL
- Автоматическая инвалидация кэша при обновлениях
- Валидация данных с Pydantic
- Docker контейнеризация
- Полное тестирование

## API Эндпоинты

### GET /address/{phone}
Получить адрес по номеру телефона. Возвращает данные из кэша Redis если доступны.

### POST /address
Создать новую связку телефон-адрес. Возвращает 409 если телефон уже существует.

### PUT /address/{phone}
Обновить адрес для существующего номера телефона.

### DELETE /address/{phone}
Удалить связку телефон-адрес.

### GET /health
Проверка состояния сервиса.

## Быстрый старт
git clone https://github.com/No1d3d/TestTaskAVETECH

cd TestTaskAVETECH/task_1

docker-compose up --build
