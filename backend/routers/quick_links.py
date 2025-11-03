from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from urllib.parse import urlparse
from .. import models, schemas
from ..database import get_db
from .users import get_current_user

router = APIRouter(prefix="/quicklinks", tags=["Quick Links"])

def get_favicon(url: str) -> str:
    """
    Generate a favicon URL using the Google Favicon service.
    If the user didn't provide an icon, this will give a default favicon.
    """
    domain = urlparse(url).netloc
    return f"https://www.google.com/s2/favicons?domain={domain}"

@router.get("/", response_model=list[schemas.QuickLinkResponse])
def get_user_links(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.QuickLink).filter(models.QuickLink.user_id == current_user.id).all()

@router.post("/", response_model=schemas.QuickLinkResponse)
def add_link(
    link: schemas.QuickLinkCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    # Convert HttpUrl to string
    url_str = str(link.url)

    # If no icon provided, auto-fetch favicon
    icon = link.icon if link.icon else get_favicon(url_str)

    new_link = models.QuickLink(
        title=link.title,
        url=url_str,
        icon=icon,
        user_id=current_user.id
    )
    db.add(new_link)
    db.commit()
    db.refresh(new_link)
    return new_link

@router.delete("/{link_id}")
def delete_link(
    link_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    link = db.query(models.QuickLink).filter(
        models.QuickLink.id == link_id,
        models.QuickLink.user_id == current_user.id
    ).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    db.delete(link)
    db.commit()
    return {"detail": "Link deleted successfully"}
