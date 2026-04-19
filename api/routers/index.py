"""Модуль для главной страницы index.html"""


from fastapi import APIRouter, Request
from core.utils.route import TimedRoute
from ..views.index import index_view, auth_success_view


router = APIRouter(
    tags=['index'],
    route_class=TimedRoute
)


@router.get("/")
def get_login_page(request: Request):
    """Эндпоинт для загрузки главной страницы"""
    return index_view(request)


@router.post("/auth_success")
def auth_success(request: Request):
    """Эндпоинт для отображения страницы после успешной аутентификации"""
    return auth_success_view(request)
