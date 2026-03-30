from typing import Optional
from pydantic import BaseModel

class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(CategoryCreate):
    id: int

    class Config:
        from_attributes = True


class NewsCreate(BaseModel):
    content: str
    title: str
    image: Optional[str] = None
    video: Optional[str] = None
    pdf:Optional[str] = None
    category_id: int

class NewsResponse(NewsCreate):
    id: int

    class Config:
        from_attributes = True

class NewsPartialUpdate(BaseModel):
    content: Optional[str] = None
    title: Optional[str] = None
    image: Optional[str] = None
    video: Optional[str] = None
    pdf:Optional[str] = None
    category_id: Optional[int] = None
