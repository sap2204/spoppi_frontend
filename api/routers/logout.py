from fastapi import Request, APIRouter
from starlette.responses import RedirectResponse

router = APIRouter()


@router.get("")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url='/')
