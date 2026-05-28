# Nginx для ShopAPI

## 1. Локальный домен

В Windows открой Блокнот от имени администратора и файл:

```text
C:\Windows\System32\drivers\etc\hosts
```

Добавь строку:

```text
127.0.0.1 shopapi.local
```

## 2. Сертификат

В Git Bash из корня проекта:

```bash
./scripts/create-local-cert.sh
```

Если `openssl` не найден, установи Git for Windows с OpenSSL или выполни команду в WSL.

## 3. Запуск

```bash
docker compose -f docker-compose.nginx.yml up --build -d
```

## 4. Адреса

- Статика: https://shopapi.local/
- Swagger по требованию задания: https://shopapi.local/api/v1
- Прямой Swagger: https://shopapi.local/swagger/index.html
- OpenAPI JSON: https://shopapi.local/openapi.json
- API alias: https://shopapi.local/api/clients -> /api/v1/clients
- pgAdmin: https://shopapi.local/admin
- Nginx status: https://shopapi.local/status

pgAdmin:

```text
login: admin@shopapi.local
password: admin
```

Подключение pgAdmin к Postgres:

```text
Host: postgres
Port: 5432
Database: shopapi
User: postgres
Password: postgres
```

## 5. Проверка

```bash
curl -k https://shopapi.local/status
curl -k https://shopapi.local/api/v1
curl -k https://shopapi.local/api/clients
```

`-k` нужен, потому что сертификат самоподписанный.
