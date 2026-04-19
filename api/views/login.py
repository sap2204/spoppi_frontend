"""Модуль описывающий вью для логина в сервисе (для авторизации)"""


from fastapi import Request
from fastapi.templating import Jinja2Templates


templates = Jinja2Templates(directory="templates")


def login_view(request: Request, base_url):
    """
    Функция-представление, которая перенаправляет на сервис авторизации
    и переходит на главное меню
    """

    kwargs = {
        "request": request,
        "return_to": f"{base_url}/api/code"
    }

    response = templates.TemplateResponse("render_auth_form.html", kwargs)
    return response
