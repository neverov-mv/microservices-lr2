# ЛР 2 — Docker Compose

## Что сделано
- Собрана система из 3 сервисов через `docker-compose.yml`: `postgres`, `init`, `app`
- `init` — одноразовый сервис, выполняет инициализацию и завершает работу
- `postgres` имеет `healthcheck` и становится `healthy`
- `app` собирается из `Dockerfile` (`build: .`), использует volume `/data` и публикуется наружу через порт из `.env`
- Конфигурация вынесена в `.env`
- Создана отдельная сеть `lr2-network`

## Состав сервисов
### postgres (postgres:15)
- БД: `testdb`, пользователь: `postgres`
- Пароль берётся из `POSTGRES_PASSWORD` (файл `.env`)
- Volume: `pgdata:/var/lib/postgresql/data`
- Healthcheck: `pg_isready -U postgres`

### init (alpine)
- `depends_on postgres` с условием `condition: service_healthy`
- Команда: печатает `Init complete` и завершается с кодом 0

### app (build: .)
- `depends_on postgres` с условием `condition: service_healthy`
- Volume: `appdata:/data`
- Порт наружу: `${APP_PORT}:8000`

## Как запустить
1) Запуск системы:
```bash
docker compose up --build
```

2) Проверка приложения:
```bash
curl http://localhost:8002
```

## Проверка работы volume appdata

1) Первичная проверка (файл отсутствует):
```bash
curl http://localhost:8002
```

Ожидаемый ответ:
Hello from Docker (no message file yet)!

2) Записать файл в volume (одноразовый контейнер):
```bash
docker run --rm -v lr2-compose_appdata:/data alpine sh -c 'echo Hello_from_volume_in_compose > /data/message.txt'
```

3) Повторная проверка:
```bash
curl http://localhost:8002
```

Ожидаемый ответ:
Hello_from_volume_in_compose

## Как остановить и удалить

Остановить:
```bash
docker compose down
```

Остановить и удалить volumes:
```bash
docker compose down -v
```
