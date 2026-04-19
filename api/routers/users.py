from fastapi import Request, APIRouter
from starlette.responses import JSONResponse

from core.routers.api_router import create_api_router
from ..views import add_user_view
from starlette.responses import RedirectResponse

#router = create_api_router(scope='spoppi_frontend')

router = APIRouter()

# Старый способ аутентификации
# def restrict_all_ips(request: Request):
#     if request.session.get('sub') not in ['admin', 'barankevich_aa', 'migunov_an', 'kozlova_ev']:
#         return True
#     return False


def restrict_all_ips(request: Request):
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")
    if request.session.get('user_name') not in ['admin', 'barankevich_aa', 'migunov_an', 'kozlova_ev']:
        return True
    return False


@router.get("/user")
def get_user_ui(request: Request):
    restricted = restrict_all_ips(request)
    if restricted:
        return JSONResponse(403)
    return add_user_view(request=request)


# @router.get("/users")
# def get_users(request: Request, in_: ArticleSchema = Depends()):
#     url = URL_FOR_USERS
#     request_params = dict(in_)
#     dd = get_request_dict(request)
#     name = request_params.get('name')
#     designation = request_params.get('designatio')
#
#     init_dict = {
#         'art_id': '',
#         'isp_code': '',
#         'designatio': '',
#         'name': '',
#         'okp_code': '',
#         'imbase_key': '',
#         'purchased': '',
#         'massa': '',
#         'mu_id': '',
#         'note': '',
#         'litera': '',
#         'art_ver_id': '',
#         'author': '',
#         'chkindate': '',
#         'modifdate': '',
#         'doc_id': '',
#         'modifuser_id': '',
#         'section_id': '',
#         'desname_for_find': '',
#         'guid': '',
#         'a_class': '',
#         'limit': 100,
#     }
#     ss = {k: v for k, v in init_dict.items() if k not in dd.keys()}
#     ss.update(dd)
#
#     if name:
#         request_params['name__contains'] = name
#         request_params['name'] = None
#     if designation:
#         request_params['designatio__contains'] = designation
#         request_params['designatio'] = None
#     d_url = add_params(url=url, params=request_params, unique=True)
#
#     r_products = requests.get(url=d_url).json()
#     if not isinstance(r_products, str):
#         results = r_products.get('results')
#     else:
#         r_products = {}
#         results = []
#     next_url = add_params(url=request.url, params={'offset': request_params['offset'] + 100},
#                           unique=True) if r_products.get('next') else None
#     previous_url = add_params(url=request.url, params={'offset': request_params['offset'] - 100},
#                               unique=True) if r_products.get('previous') else None
#     # for record in results:
#         # record['chkindate'] = record['chkindate'].split('T')[0] if len(record['chkindate'].split('T')) > 1 else record['chkindate']
#         # record['modifdate'] = record['modifdate'].split('T')[0] if len(record['modifdate'].split('T')) > 1 else record['modifdate']
#     return article_view(request=request,
#                         params=request_params,
#                         url=d_url,
#                         results=results,
#                         next=next_url,
#                         previous=previous_url,
#                         count=r_products.get('count') if r_products.get('count') else 0,
#                         dd=ss)