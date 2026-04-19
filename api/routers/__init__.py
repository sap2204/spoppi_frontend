from fastapi.routing import APIRouter

from .product import router as product_router
from .articles import router as article_router
from .duplicates import router as duplicate_router
from .users import router as user_router
from .code import router as code_router
from .login import router as login_router
from .logout import router as logout_router
from .index import router as index_router
from .hierarchy import router as hierarchy_router

router = APIRouter()
router.include_router(product_router, prefix='/product')
router.include_router(article_router, prefix='/article')
router.include_router(duplicate_router, prefix='/duplicate')
router.include_router(user_router, prefix='/user')
router.include_router(login_router, prefix='/login')
router.include_router(logout_router, prefix='/logout')
router.include_router(code_router, prefix='/api/code')
router.include_router(index_router)
router.include_router(hierarchy_router, prefix='/hierarchy')
