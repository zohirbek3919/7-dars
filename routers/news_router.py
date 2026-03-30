from sys import prefix

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, APIRouter, UploadFile

from schemas import (NewsCreate, NewsResponse, NewsPartialUpdate)
from database import get_db
import crud

router = APIRouter()


@router.post('/', response_model=NewsResponse)
async def create_news_endpoint(
    title: str,
    content: str,
    category_id: int,
    image: UploadFile = None,
    video: UploadFile = None,
    pdf: UploadFile = None,
    db: AsyncSession = Depends(get_db)
):
    news = NewsCreate(
        title=title,
        content=content,
        category_id=category_id
    )
    return await crud.create_news(news, db, video, pdf, image)


@router.get('/', response_model=list[NewsResponse])
async def read_news_endpoint(
    db: AsyncSession = Depends(get_db)
):
    return await crud.read_news_all(db)


@router.get('/{news_id}/', response_model=NewsResponse)
async def read_single_news_endpoint(
    news_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await crud.read_news(news_id, db)


@router.put('/{news_id}/', response_model=NewsResponse)
async def update_news_endpoint(
    news_id: int,
    news: NewsCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.update_news(news_id, news, db)

@router.patch('/{news_id}/', response_model=NewsResponse)
async def update_news_endpoint(
    news_id: int,
    news: NewsPartialUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.partial_update_news(news_id, news, db)


@router.delete('/{news_id}/', response_model=dict)
async def delete_news_endpoint(
    news_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await crud.delete_news(news_id, db)