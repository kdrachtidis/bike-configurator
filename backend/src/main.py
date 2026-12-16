import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi_sqlalchemy import DBSessionMiddleware
from sqlmodel import SQLModel
from starlette.responses import JSONResponse
# Status codes are imported by FastAPI when needed

import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)

from src.utils.database import create_db_and_tables
from src.utils import web

from src.views import biketype as biketype
from src.views import bikecomponent as bikecomponent
from src.views import bikepart as bikepart
from src.views import bikeproduct as bikeproduct
from src.views import accessorycomponent as accessorycomponent
from src.views import accessorypart as accessorypart
from src.views import accessoryproduct as accessoryproduct
from src.views import user as auth

from src.content.create_content import create_initial_content

origins = [
    "http://localhost:8000",
    "http://localhost:8080",
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    create_initial_content()
    yield


def get_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan, title="Bike configurator")
    app.include_router(web.router)
    app.include_router(biketype.router, prefix="/api")
    app.include_router(bikecomponent.router, prefix="/api")
    app.include_router(bikepart.router, prefix="/api")
    app.include_router(bikeproduct.router, prefix="/api")
    app.include_router(accessorycomponent.router, prefix="/api")
    app.include_router(accessorypart.router, prefix="/api")
    app.include_router(accessoryproduct.router, prefix="/api")
    app.include_router(auth.router, prefix="/api")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.add_middleware(DBSessionMiddleware, db_url=os.environ['DATABASE_URL'])
    return app


app = get_app()


@app.middleware("http")
async def create_cookie(request: Request, call_next):
    response = await call_next(request)
    response.set_cookie(key="cookie",
                        value="Bike Configurator")
    return response


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
