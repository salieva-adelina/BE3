import os

from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html

from app.api.v1.router import api_router
from app.db.session import Base, engine
from app.models import *  # noqa: F401,F403 - регистрирует модели для create_all

if os.getenv("APP_CREATE_TABLES", "true").lower() == "true":
    Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ShopAPI",
    description="REST API магазина бытовой техники. Реализованы клиенты, товары, поставщики и изображения.",
    version="1.0.0",
    docs_url=None,
    openapi_url="/openapi.json",
)

app.include_router(api_router)


@app.get("/swagger/index.html", include_in_schema=False)
def swagger_ui():
    return get_swagger_ui_html(openapi_url=app.openapi_url, title="ShopAPI Swagger")


@app.get("/", include_in_schema=False)
def root():
    return {"message": "Open /swagger/index.html"}
