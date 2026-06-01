from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from app.models import LinkCreate, LinkResponse
from app.storage import link_storage

app = FastAPI(title="URL Shortening", version="0.1.0")


@app.post("/links", response_model=LinkResponse, status_code=status.HTTP_201_CREATED)
async def create_link(data: LinkCreate):
    try:
        link = link_storage.create(
            original_url=str(data.original_url),
            custom_code=data.custom_code,
            ttl_seconds=data.ttl_seconds,
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Code '{data.custom_code}' already exists",
        )
    return link


@app.get("/{short_code}")
async def redirect_to_url(short_code: str):
    link = link_storage.get(short_code)

    if link is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Link not found")

    if link_storage.is_expired(short_code):
        raise HTTPException(status_code=status.HTTP_410_GONE, detail="Link has expired")

    return RedirectResponse(url=link["original_url"], status_code=status.HTTP_302_FOUND)