from typing import Any
from fastapi.routing import APIRouter



from app.api.routes import users, utils
from app.api.routes import keycloak as keycloak_routes
from app.core.config import settings



def make_auth(router: APIRouter, secure: bool = True) -> APIRouter:
    """Gắn security cho tất cả route trong router.
    secure=True → thêm BearerAuth
    secure=False → bỏ security (public)
    """
    for route in router.routes:
        r: Any = route 
        if r.openapi_extra is None:
            r.openapi_extra = {}
        if secure:
            r.openapi_extra.update({"security": [{"BearerAuth": []}]})
        else:
            r.openapi_extra.update({"security": []})
    return router



api_router: APIRouter = APIRouter()
api_router.include_router(make_auth(users.router))
api_router.include_router(make_auth(utils.router))
api_router.include_router(make_auth(keycloak_routes.router))
