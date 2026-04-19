"""Функция-представление для главной страницы index.html"""


from fastapi import Request
from starlette.templating import Jinja2Templates


templates = Jinja2Templates(directory="templates")


def index_view(request: Request):
    """Функция загружает шаблон для главной страницы"""
    kwargs = {
        "request": request
    }
    response = templates.TemplateResponse("index.html", kwargs, status_code=200)
    return response


def auth_success_view(request: Request):
    """Функция загружает шаблон для страницы с успешной аутентификацией"""
    kwargs = {
        'request': request,
        'title': 'Аутентификация успешна'
    }
    response = templates.TemplateResponse('auth_success.html', kwargs, status_code=200)
    return response
