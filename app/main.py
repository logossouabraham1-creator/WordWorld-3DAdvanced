from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database.database import initialize_database
from app.database.seed_data import seed_database
from app.routes.search import router as search_router


BASE_DIR = Path(__file__).resolve().parent.parent


@asynccontextmanager
async def manage_app(app: FastAPI):
    initialize_database()
    seed_database()

    yield


app = FastAPI(
    title="WordWorld 3D",
    description="An interactive visual encyclopedia.",
    version="0.1.0",
    lifespan=manage_app,
)


app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)


templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)


app.include_router(search_router)


@app.get("/", name="home")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={},
    )