from fastapi import Request
from starlette.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")


def add_user_view(request: Request):
    kwargs = {
        'request': request,
        'active_page': 'users'
    }
    response = templates.TemplateResponse("add_user.html", kwargs, status_code=200)
    return response


def all_users(request: Request, params: dict, url: str, results: list, next: str, previous: str, count: int,
              dd: dict = {}):
    kwargs = {
        'request': request,
        'params': params,
        'url': url,
        'results': results,
        'next': next,
        'previous': previous,
        'count': count,
        'dd': dd,
        'active_page': 'users'
    }
    response = templates.TemplateResponse("users.html", kwargs, status_code=200)
    return response
