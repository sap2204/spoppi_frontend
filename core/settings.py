import json
import warnings

CONFIG_NAME = "config.json"

with open(CONFIG_NAME) as file:
    config = json.load(file)

# App settings
app_config = config.get('app', None)
if not app_config:
    warnings.warn('Отсутствует конфигурация приложения "app"')
else:
    DEBUG = app_config.get('DEBUG')
    APP_HOST = app_config.get('APP_HOST')
    APP_PORT = app_config.get('APP_PORT')
    APP_NAME = app_config.get('APP_NAME')
    APP_VERSION = app_config.get('APP_VERSION')
    SECRET_KEY_FOR_SESSION = app_config.get('SECRET_KEY_FOR_SESSION')

# URLs settings
app_config = config.get('urls', None)
if not app_config:
    warnings.warn('Отсутствует конфигурация приложения "urls"')
else:
    URL_FOR_PRODUCTS = app_config.get('products')
    URL_FOR_DUPLICATES = app_config.get('duplicates')
    URL_FOR_ARTICLES = app_config.get('articles')
    URL_FOR_USERS = app_config.get('users')

# OAuth settings
oauth_config = config.get('oauth', None)
if not oauth_config:
    warnings.warn('Отсутствует конфигурация приложения "oauth"')
else:
    SECRET_KEY = oauth_config.get('secret_key', False)  # CLIENT_SECRET - provided by authorization server
    AUDIENCE = oauth_config.get('audience', False)  # CLIENT_ID  - provided by authorization server
    ISSUER = oauth_config.get('issuer', False)  # ISSUER - provided by authorization server
    MIDDLEWARE_ACCESS_ENABLED = oauth_config.get('middleware_access_enabled', False)
    PROVIDER = oauth_config.get('provider', False)
