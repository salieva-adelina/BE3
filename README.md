# ShopAPI

REST API магазина бытовой техники на Python: FastAPI + PostgreSQL + SQLAlchemy.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Запусти PostgreSQL:

```bash
docker compose up -d
```

Запусти API:

```bash
uvicorn app.main:app --reload --port 8000
```

Swagger будет доступен по адресу:

```text
http://localhost:8000/swagger/index.html
```

Все методы начинаются с `/api/v1/...`.
