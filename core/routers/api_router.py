from fastapi import APIRouter, Depends, Request, HTTPException

from ..settings import MIDDLEWARE_ACCESS_ENABLED
from ..utils.route import TimedRoute


def create_api_router(scope: str = None):
    outer_scope = scope

    def router_scope(request: Request):
        if MIDDLEWARE_ACCESS_ENABLED:
            if outer_scope:
                required_scope = outer_scope
                if required_scope not in request.state.scope.split(' '):
                    raise HTTPException(
                        status_code=403,
                        detail=f'Предоставленный токен не обладает необходимым scope.',
                    )

    return APIRouter(
        tags=[scope],
        responses={404: {"description": "Not found"}},
        dependencies=[Depends(router_scope)],
        route_class=TimedRoute)
