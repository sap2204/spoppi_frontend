import requests
from datetime import datetime as dt
from fastapi import Request, APIRouter, Depends, Form, Body

from core.routers.api_router import create_api_router
from core.settings import URL_FOR_ARTICLES
from core.utils.request import get_request_dict
from core.utils.url import add_params
from ..routers.schemas import ArticleSchema
from ..views.article import article_view, add_article_to_journal, search_article_view, show_article_versions
from fastapi import APIRouter
from starlette.responses import RedirectResponse

#router = create_api_router(scope='spoppi_frontend')
router = APIRouter()

SERVER_ROUTE_URL_ARTICLES_JOURNAL = 'http://10.97.0.13:8001/api/ips_articles_journal'


@router.get("")
def get_articles(request: Request, in_: ArticleSchema = Depends()):
    """Эндпоинт принимает данные из запроса, отправляет запрос с параметрами запросами на сторонний сервис,
    который отдает записи изделий по фильтрам из параметров запроса. Далее рендерится HTML шаблон,
    в котором отображаются записи изделий. В этом шаблоне можно добавить запись в журнал БД и отфильтровать записи"""
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")

    url = URL_FOR_ARTICLES
    request_params = dict(in_)
    dd = get_request_dict(request)
    name = request_params.get('name')
    designation = request_params.get('designatio')

    init_dict = {
        'art_id': '',
        'isp_code': '',
        'designatio': '',
        'name': '',
        'okp_code': '',
        'imbase_key': '',
        'purchased': '',
        'massa': '',
        'mu_id': '',
        'note': '',
        'litera': '',
        'art_ver_id': '',
        'author': '',
        'chkindate': '',
        'modifdate': '',
        'doc_id': '',
        'modifuser_id': '',
        'section_id': '',
        'desname_for_find': '',
        'guid': '',
        'a_class': '',
        'limit': 100,
    }
    ss = {k: v for k, v in init_dict.items() if k not in dd.keys()}
    ss.update(dd)

    if name:
        request_params['name__contains'] = name
        request_params['name'] = None
    if designation:
        request_params['designatio__contains'] = designation
        request_params['designatio'] = None
    d_url = add_params(url=url, params=request_params, unique=True)

    r_products = requests.get(url=d_url).json()
    if not isinstance(r_products, str):
        results = r_products.get('results')
    else:
        r_products = {}
        results = []
    next_url = add_params(url=request.url, params={'offset': request_params['offset'] + 100},
                          unique=True) if r_products.get('next') else None
    previous_url = add_params(url=request.url, params={'offset': request_params['offset'] - 100},
                              unique=True) if r_products.get('previous') else None
    # for record in results:
        # record['chkindate'] = record['chkindate'].split('T')[0] if len(record['chkindate'].split('T')) > 1 else record['chkindate']
        # record['modifdate'] = record['modifdate'].split('T')[0] if len(record['modifdate'].split('T')) > 1 else record['modifdate']
    return article_view(request=request,
                        params=request_params,
                        url=d_url,
                        results=results,
                        next=next_url,
                        previous=previous_url,
                        count=r_products.get('count') if r_products.get('count') else 0,
                        dd=ss)


# @router.get("/journal")
# def get_articles(request: Request):
#     return add_article_to_journal(request=request)


@router.get("/search_article")
def search_article(request: Request):
    """Эндпоинт, который загружает шаблон с формой для поиска объекта по полю art_id"""
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")

    return search_article_view(request)


@router.get("/versions")
def get_article_versions(request: Request, art_id: str):
    """Эндпоинт принимает в запросе art_id, валидирует art_id, ищет объект с переданным art_id,
    находит для этого объекта его версии и загружает шаблон с карточкой объекта и его версии"""

    if not request.session.get('user_id'):
        return RedirectResponse(url="/")

    # на этих URL есть фильтрация по art_id, т.к. эндпоинты отдает только первые 100 записей
    url_articles = URL_FOR_ARTICLES + f"?art_id={art_id}"
    url_v_articles = f"http://localhost:8001/api/ips_v_articles?art_id={art_id}"

    # Проверка на корректность ввода art_id
    try:
        art_id = int(art_id.strip())
    except:
        error = f"Некорректное значение art_id = {art_id}"
        return search_article_view(request, error=error)

    # Проверка существования объекта с переданным art_id
    article_response = requests.get(url_articles)
    if article_response.status_code == 404:
        error = f"Нет объекта с art_id: {art_id}"
        return search_article_view(request, error=error)

    # Получение данных объекта (список словарей), достаю только словарь
    article = article_response.json()["results"][0]

    # Запрос на получение версий объекта по art_id
    versions_response = requests.get(url_v_articles)
    if versions_response.status_code == 404:
        error = f"Нет данных о версиях объекта с art_id = {art_id}"
        return search_article_view(request, error)

    # Получение версий объекта
    versions = versions_response.json()["results"]
    return show_article_versions(request, article, versions)




@router.get("/show_template/journal")
def show_template(request: Request):
    """Эндпоинт для отображения формы добавления записи в журнал"""
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")
    return add_article_to_journal(request=request)


@router.post("/journal")
def get_articles(request: Request, art_id: int = Body(embed=True)):
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")
    apply_time = dt.utcnow().strftime('%Y-%m-%dT%H:%M:%S')
    res_dict = {
        'art_id': art_id,
        'apply_time': apply_time
    }
    requests.post(url=SERVER_ROUTE_URL_ARTICLES_JOURNAL, json=[res_dict])

    return add_article_to_journal(request=request)
