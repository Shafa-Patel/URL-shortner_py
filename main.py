import secrets
import string

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from db import engine, get_db
from models import Base, Url
from schema import long_url_request, long_url_response

ALPHABET = string.ascii_letters + string.digits


Base.metadata.create_all(bind=engine)

app = FastAPI()


def long_to_short(n: int = 6) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(n))


def serialize_url(entry: Url, base_url: str) -> dict:
    return {
        "long_url": entry.long_url,
        "short_code": entry.short_code,
        "short_url": f"{base_url.rstrip('/')}/{entry.short_code}",
    }


@app.post("/post_long_url", response_model=long_url_response)
def process(
    url: long_url_request,
    request: Request,
    db: Session = Depends(get_db),
):
    original_url = str(url.long_url)
    base_url = str(request.base_url)

    existing = db.scalar(select(Url).where(Url.long_url == original_url))
    if existing:
        return serialize_url(existing, base_url)

    for _ in range(10):
        new_short_code = long_to_short()
        if db.scalar(select(Url).where(Url.short_code == new_short_code)):
            continue

        new_url = Url(long_url=original_url, short_code=new_short_code)
        db.add(new_url)
        try:
            db.commit()
            db.refresh(new_url)
            return serialize_url(new_url, base_url)
        except IntegrityError:
            db.rollback()
            existing = db.scalar(select(Url).where(Url.long_url == original_url))
            if existing:
                return serialize_url(existing, base_url)

    raise HTTPException(
        status_code=500, detail="Could not generate a unique short code"
    )


@app.get("/all", response_model=list[long_url_response])
def get_all_urls(request: Request, db: Session = Depends(get_db)):
    base_url = str(request.base_url)
    urls = db.scalars(select(Url)).all()
    return [serialize_url(u, base_url) for u in urls]


@app.get("/{short_code}")
def redirect_to_long_url(short_code: str, db: Session = Depends(get_db)):
    entry = db.scalar(select(Url).where(Url.short_code == short_code))
    if not entry:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return RedirectResponse(url=entry.long_url, status_code=307)

