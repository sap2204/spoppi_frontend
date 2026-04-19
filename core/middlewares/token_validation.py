import requests
from fastapi import Request
from jose import jwt, jwe
from jose.exceptions import JWEParseError, JWEError, ExpiredSignatureError, JWTClaimsError
from starlette.responses import JSONResponse, RedirectResponse

from api.views.stuff import auth_required_view
from core.settings import SECRET_KEY, AUDIENCE, ISSUER, PROVIDER, APP_HOST, APP_PORT
from core.utils.url import add_params


def get_token_payload_if_valid_by_request(req: Request):
    headers = {k: v for k, v in req.headers.items()}
    token_in = headers.get('Authorization')
    token_type, token = token_in.split(' ')
    if token_type.lower() != 'bearer':
        raise AttributeError
    dec = jwe.decrypt(token, key=SECRET_KEY).decode()
    payload = jwt.decode(dec, key=SECRET_KEY, audience=AUDIENCE, issuer=ISSUER)
    return payload


def get_token_payload_if_valid(token: str):
    dec = jwe.decrypt(token, key=SECRET_KEY).decode()
    payload = jwt.decode(dec, key=SECRET_KEY, audience=AUDIENCE, issuer=ISSUER)
    return payload


class TokenValidationMiddleware:
    """
    Класс для проверки токена, установки scope в state,
     установки в сессию ключа sub со своим значением
     """

    async def __call__(self, request: Request, call_next):
        if request.url.path == '/api/code' or request.url.path == '/login':
            response = await call_next(request)
            return response
        try:
            payload = get_token_payload_if_valid_by_request(request)
        except JWEParseError:
            return JSONResponse(
                status_code=400,
                content='Необходим JWE токен доступа',
            )
        except JWEError:
            return JSONResponse(
                status_code=400,
                content='Неверный токен доступа',
            )
        except JWTClaimsError:  # Invalid audience
            return JSONResponse(
                status_code=400,
                content='Токен не предназначен для данного сервиса',
            )
        except ExpiredSignatureError:
            return JSONResponse(
                status_code=401,
                content='Токен доступа просрочен',
            )
        except AttributeError:
            return JSONResponse(
                status_code=400,
                content='Необходим Bearer заголовок авторизации',
            )
        scope = payload.get('scopes')
        request.state.scope = scope
        request.session['sub'] = payload['sub']
        response = await call_next(request)
        return response


class AuthorizationFlowMiddleware:
    """
    Класс делает: проверка наличия сессии у пользователя, валидирование access_token,
    автоматическое обновление истекших токенов через refresh_token,
    перенаправление на повторный вход, если все сломалось,
    сохранение новых токенов в сессию,
    добавление Authorization заголовок для внутренних сервисов
    """

    async def __call__(self, request: Request, call_next):
        if request.url.path == '/api/code' or request.url.path == '/login':
            response = await call_next(request)
            return response
        session = dict(request.session)
        if session == {}:
            return auth_required_view(request)
        else:
            access_token = request.session['access_token']
            token_type = request.session['token_type']
            try:
                get_token_payload_if_valid(access_token)
                request.scope['headers'].append(
                    (b'Authorization', f'{token_type} {access_token}'.encode()))
            except ExpiredSignatureError:
                client_id = AUDIENCE
                redirect_uri = request.url
                grant_type = 'refresh_token'
                scope = 'spoppi_frontend'
                refresh_token = request.session['refresh_token']
                params = {
                    'client_id': client_id,
                    'redirect_uri': redirect_uri,
                    'grant_type': grant_type,
                    'scope': scope,
                    'refresh_token': refresh_token,
                }
                token_request = requests.post(url=f'{PROVIDER}/oauth/token', data=params, verify=False)
                if token_request.status_code != 200:
                    request.session.clear()
                    response_type = 'code'
                    params = {
                        'client_id': client_id,
                        'redirect_uri': redirect_uri,
                        'response_type': response_type,
                        'scope': scope,
                    }
                    return RedirectResponse(url=add_params(f'{PROVIDER}/oauth/authorize', params, unique=True))
                token_request_json = token_request.json()
                request.session['access_token'] = token_request_json['access_token']
                request.session['refresh_token'] = token_request_json['refresh_token']
                request.session['token_type'] = token_request_json['token_type']
                request.state.scope = scope
                request.scope['headers'].append(
                    (b'Authorization', f'{token_request_json["token_type"]} {token_request_json["access_token"]}'.encode()))
        response = await call_next(request)
        return response
