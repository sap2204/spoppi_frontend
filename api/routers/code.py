import requests
from fastapi import Request, APIRouter
from starlette.responses import RedirectResponse

from core.settings import AUDIENCE, PROVIDER
from core.utils.url import add_params

router = APIRouter()


@router.post("")
async def set_session(request: Request):
    """Эндпоинт принимает форму с данными от сервиса аутентификации,
    собирает данные из формы в словарь, создает сессию с ключом 'user_id',
    перенаправляет на страницу успешной аутентификации"""

    form_data = await request.form()
    data_dict = {}
    for k, v in form_data.items():
        data_dict[k] = v
    user_name = data_dict['openid.claimed_id'].split('=')[-1]
    request.session["user_id"] = data_dict["openid.assoc_handle"]
    request.session["user_name"] = user_name
    return RedirectResponse(url="/auth_success")


# @router.get("")
# def set_session(request: Request):
#     client_id = AUDIENCE
#     return_to = request.query_params.get('state')
#     redirect_uri = str(request.url)
#     code = request.query_params.get('code')
#     grant_type = 'authorization_code'
#     scope = 'spoppi_frontend'
#     params = {
#         'client_id': client_id,
#         'redirect_uri': redirect_uri.split('?')[0],
#         'grant_type': grant_type,
#         'code': code,
#     }
#     token_request = requests.post(url=f'{PROVIDER}/oauth/token', data=params, verify=False)
#     if token_request.status_code != 200:
#         request.session.clear()
#         client_id = AUDIENCE
#         redirect_uri = redirect_uri.split('?')[0]
#         response_type = 'code'
#         scope = 'spoppi_frontend'
#         params = {
#             'client_id': client_id,
#             'redirect_uri': redirect_uri,
#             'response_type': response_type,
#             'scope': scope,
#         }
#         return RedirectResponse(url=add_params(f'{PROVIDER}/oauth/authorize', params, unique=True))
#     token_request_json = token_request.json()
#     request.session['access_token'] = token_request_json['access_token']
#     request.session['refresh_token'] = token_request_json['refresh_token']
#     request.session['token_type'] = token_request_json['token_type']
#     request.state.scope = scope
#     request.scope['headers'].append(
#         (b'Authorization', f'{token_request_json["token_type"]} {token_request_json["access_token"]}'.encode()))
#     return RedirectResponse(return_to)
