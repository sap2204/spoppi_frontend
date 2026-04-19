from fastapi import Request
from starlette.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")


def article_view(request: Request, params: dict, url: str, results: list, next: str, previous: str, count: int,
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
        'active_page': 'article'
    }
    response = templates.TemplateResponse("article.html", kwargs, status_code=200)
    return response


def search_article_view(request: Request, error=None):
    """Функция-представление, которая формирует шаблон с формой поиска объекта по полю art_id"""
    kwargs = {
        'request': request,
        'errors': error,
        'active_page': 'article_versions'
    }
    response = templates.TemplateResponse("search_article.html", kwargs)
    return response


def show_article_versions(request: Request, article, versions, error=None):
    kwargs = {
        'request': request,
        'article': article,
        'versions': versions,
        'errors': error
    }
    response = templates.TemplateResponse("article_versions.html", kwargs)
    return response



def add_article_to_journal(request: Request):
    kwargs = {
        'request': request,
        'active_page': 'article_journal'
    }
    response = templates.TemplateResponse("article_journal.html", kwargs, status_code=200)
    return response
