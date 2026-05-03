from fastapi import FastAPI

import app.db.models  # noqa: F401
from app.api.routes_auth import router as auth_router
from app.api.routes_chat import router as chat_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name)

    app.include_router(auth_router)
    app.include_router(chat_router)

    @app.get("/health")
    async def health():
        return {"status": "ok", "env": settings.env}

    @app.on_event("startup")
    async def on_startup():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    return app


app = create_app()