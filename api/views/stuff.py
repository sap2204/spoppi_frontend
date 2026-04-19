from fastapi import Request
from starlette.templating import Jinja2Templates


templates = Jinja2Templates(directory="templates")


def auth_required_view(request: Request):
    kwargs = {
        'request': request
    }
    response = templates.TemplateResponse("auth_required.html", kwargs, status_code=200)
    return response
