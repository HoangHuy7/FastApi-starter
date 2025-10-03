from typing import Any
from fastapi.routing import APIRouter



from app.api.routes import users, utils
from app.api.routes import keycloak as keycloak_routes
from app.core.config import settings



def make_auth(router: APIRouter, secure: bool = True) -> APIRouter:
    """Applies security settings to all routes within a router.

    This function iterates through all routes in a given APIRouter and modifies
    their OpenAPI schema definition to either require Bearer Authentication or
    be publicly accessible.

    Args:
        router: The APIRouter to which the security settings will be applied.
        secure: If True, marks routes as requiring BearerAuth. If False, marks
                them as public (no security). Defaults to True.

    Returns:
        The modified APIRouter with updated security definitions.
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
