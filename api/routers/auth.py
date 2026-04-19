from fastapi import Request, APIRouter, Depends
from starlette.responses import JSONResponse

from core.utils.route import TimedRoute
from ..views import add_user_view

router = APIRouter(
    tags=["document_transition"],
    responses={404: {"description": "Not found"}},
    dependencies=[Depends(router_scope)],
    route_class=TimedRoute
)


def restrict_all_ips(request: Request):
    if request:
        return True


@router.get("")
def get_user_ui(request: Request):
    restricted = restrict_all_ips(request)
    if restricted:
        return JSONResponse(403)
    return add_user_view(request=request)
