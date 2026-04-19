from fastapi import Request
from starlette.templating import Jinja2Templates


templates = Jinja2Templates(directory="templates")


def product_view(request: Request, params: dict, url: str, results: list, next: str, previous: str, count: int, dd: dict = {}):
    kwargs = {
        'request': request,
        'params': params,
        'url': url,
        'results': results,
        'next': next,
        'previous': previous,
        'count': count,
        'dd': dd,
        'active_page': 'product'
    }
    response = templates.TemplateResponse("product.html", kwargs, status_code=200)
    return response
