import requests
from fastapi import Request, APIRouter, Depends

from core.routers.api_router import create_api_router
from core.settings import URL_FOR_PRODUCTS
from ..routers.schemas import ProductSchema
from ..views import product_view
from core.utils.request import get_request_dict
from core.utils.url import add_params
from starlette.responses import RedirectResponse

#router = create_api_router(scope='spoppi_frontend')

router = APIRouter()


@router.get("")
def get_products(request: Request, in_: ProductSchema = Depends()):
    if not request.session.get('user_id'):
        return RedirectResponse(url="/")

    url = URL_FOR_PRODUCTS
    request_params = dict(in_)
    dd = get_request_dict(request)
    name = request_params.get('name')
    designation = request_params.get('designation')

    init_dict = {
        'id_prod': '',
        'name': '',
        'designation': '',
        'type_prod': '',
        'id_art': '',
        'version_prod': '',
        'id_user_work': '',
        'version_pp': '',
        'imbase_key': '',
        'rasc': '',
        'shop_m': '',
        'shop_g': '',
        'area_m': '',
        'purchased': '',
        'producer': '',
        'name2': '',
        'okp_code': '',
        'performance_prod': '',
        'functional_group_code': '',
        'limit': 100,
    }
    ss = {k: v for k, v in init_dict.items() if k not in dd.keys()}
    ss.update(dd)
    if name:
        request_params['name__contains'] = name
        request_params['name'] = None
    if designation:
        request_params['designation__contains'] = designation
        request_params['designation'] = None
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
    return product_view(request=request,
                        params=request_params,
                        url=d_url,
                        results=results,
                        next=next_url,
                        previous=previous_url,
                        count=r_products.get('count') if r_products.get('count') else 0,
                        dd=ss)
