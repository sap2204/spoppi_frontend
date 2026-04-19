"""Модуль для поиска предков и потомков объектов"""

from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from services.services import parents_children_service
from ..views.hierarchy import hierarchy_view

router = APIRouter()

@router.get("/")
def get_hierarchy_page(request: Request):
    """Отображает главную страницу иерархии с поиском"""
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")
    return hierarchy_view(request)

@router.post("/redirect")
def redirect_to_hierarchy(object_id: int = Form(...)):
    """Перенаправляет на страницу иерархии конкретного объекта"""
    return RedirectResponse(url=f"/hierarchy/{object_id}", status_code=303)

@router.get("/{object_id}")
def get_object_hierarchy(request: Request, object_id: int):
    """Отображает иерархию для конкретного объекта"""
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")
    
    try:
        hierarchy = parents_children_service.get_hierarchy(object_id)
        return hierarchy_view(request, object_id=object_id, hierarchy=hierarchy)
    except Exception as e:
        return hierarchy_view(request, object_id=object_id, errors=str(e))
