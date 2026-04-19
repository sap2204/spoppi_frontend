import warnings

from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from starlette.staticfiles import StaticFiles

from api.routers import router as product_router
from .middlewares.token_validation import TokenValidationMiddleware, AuthorizationFlowMiddleware
from .settings import SECRET_KEY_FOR_SESSION, MIDDLEWARE_ACCESS_ENABLED, SECRET_KEY, ISSUER, AUDIENCE

app = FastAPI()

# Middlewares
origins = [
    'http://localhost:8002/api/user',
    'http://10.97.0.13:8002',
    'http://10.97.0.13',
    '10.97.0.13:8002',
    '10.97.0.13',
    'http://localhost:7000/api/user',
]


app.add_middleware(CORSMiddleware,
                   allow_origins=origins,
                   allow_credentials=True,
                   allow_methods=['*'],
                   allow_headers=['*'])
if MIDDLEWARE_ACCESS_ENABLED:
    # app.add_middleware(BaseHTTPMiddleware, dispatch=TokenValidationMiddleware())
    # app.add_middleware(BaseHTTPMiddleware, dispatch=AuthorizationFlowMiddleware())
    app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY_FOR_SESSION)
    if not SECRET_KEY:
        warnings.warn(f'No SECRET_KEY (Client secret) provided in config.json')
    if not ISSUER:
        warnings.warn(f'No ISSUER (Authorization server name) provided in config.json')
    if not AUDIENCE:
        warnings.warn(f'No AUDIENCE (Client ID) provided in config.json')

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Prefixes
# oauth_prefix = '/api'

# Routers
app.include_router(product_router)
