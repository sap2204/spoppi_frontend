from fastapi import Request
from starlette.templating import Jinja2Templates


templates = Jinja2Templates(directory="templates")


def hierarchy_view(request: Request, object_id: int = None, hierarchy: dict = None, errors: str = None):
    kwargs = {
        'request': request,
        'object_id': object_id,
        'hierarchy': hierarchy,
        'errors': errors,
        'active_page': 'hierarchy'
    }
    response = templates.TemplateResponse("hierarchy.html", kwargs, status_code=200)
    return response
