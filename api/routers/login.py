import requests
from fastapi import Request, APIRouter
from jose.exceptions import ExpiredSignatureError
from starlette.responses import RedirectResponse

from core.middlewares.token_validation import get_token_payload_if_valid
from core.settings import AUDIENCE, APP_HOST, APP_PORT, PROVIDER
from core.utils.url import add_params

from api.views.login import login_view

router = APIRouter()


@router.post("")
def login(request: Request):
    """Эндпоинт для авторизации"""

    # Формируется базовый URL
    base_url = f"{request.url.scheme}://{request.url.netloc}"
    return login_view(request, base_url)




# @router.get("")
# def get_login_page(request: Request):
#     client_id = AUDIENCE
#     redirect_uri = request.url.scheme + '://' + request.url.netloc + '/api/code'
#     scope = 'spoppi_frontend'
#     response_type = 'code'
#     return_to = request.query_params.get('back_url')
#     params = {
#         'client_id': client_id,
#         'redirect_uri': redirect_uri,
#         'response_type': response_type,
#         'scope': scope,
#         'state': return_to,
#     }
#     return RedirectResponse(url=add_params(f'{PROVIDER}/oauth/authorize', params, unique=True))
#
#
# @router.post("")
# def login(request: Request, back_ref: str):
#     session = dict(request.session)
#     if session == {}:
#         client_id = AUDIENCE
#         redirect_uri = f'http://{APP_HOST}:{APP_PORT}/api/code'
#         response_type = 'code'
#         scope = 'spoppi_frontend'
#         params = {
#             'client_id': client_id,
#             'redirect_uri': redirect_uri,
#             'response_type': response_type,
#             'scope': scope,
#             'state': str(request.url),
#         }
#         return RedirectResponse(url=add_params(f'{PROVIDER}/oauth/authorize', params, unique=True))
#     else:
#         access_token = request.session['access_token']
#         token_type = request.session['token_type']
#         try:
#             get_token_payload_if_valid(access_token)
#             request.scope['headers'].append(
#                 (b'Authorization', f'{token_type} {access_token}'.encode()))
#         except ExpiredSignatureError:
#             client_id = AUDIENCE
#             redirect_uri = request.url
#             grant_type = 'refresh_token'
#             scope = 'spoppi_frontend'
#             refresh_token = request.session['refresh_token']
#             params = {
#                 'client_id': client_id,
#                 'redirect_uri': redirect_uri,
#                 'grant_type': grant_type,
#                 'scope': scope,
#                 'refresh_token': refresh_token,
#             }
#             token_request = requests.post(url=f'{PROVIDER}/oauth/token', data=params, verify=False)
#             if token_request.status_code != 200:
#                 request.session.clear()
#                 response_type = 'code'
#                 params = {
#                     'client_id': client_id,
#                     'redirect_uri': redirect_uri,
#                     'response_type': response_type,
#                     'scope': scope,
#                 }
#                 return RedirectResponse(url=add_params(f'{PROVIDER}/oauth/authorize', params, unique=True))
#             token_request_json = token_request.json()
#             request.session['access_token'] = token_request_json['access_token']
#             request.session['refresh_token'] = token_request_json['refresh_token']
#             request.session['token_type'] = token_request_json['token_type']
#             request.state.scope = scope
#             request.scope['headers'].append(
#                 (b'Authorization', f'{token_request_json["token_type"]} {token_request_json["access_token"]}'.encode()))
#     return RedirectResponse(url=back_ref)

