from pathlib import Path

from fastapi import APIRouter, Request, Form, Depends, Cookie, HTTPException
from sqlmodel import Session
from starlette.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from src.crud.bikepart import search_bikeparts_by_name
from src.utils.database import get_session

router = APIRouter()

templates = Jinja2Templates(
    directory=str(Path(__file__).resolve().parents[1] / "templates")
)


@router.get("/", response_class=HTMLResponse)
def home(request: Request, cookie: str | None = Cookie(None)):
    print(cookie)
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={},
    )


@router.post("/search", response_class=HTMLResponse)
def search(*, part_name: str = Form(...),
           request: Request,
           session: Session = Depends(get_session)):
    part_name = part_name.strip()
    if not part_name:
        raise HTTPException(status_code=422, detail="Part name cannot be empty")

    parts = search_bikeparts_by_name(name=part_name, session=session)
    return templates.TemplateResponse(
        request=request,
        name="search_results.html",
        context={"parts": parts, "query": part_name},
    )
